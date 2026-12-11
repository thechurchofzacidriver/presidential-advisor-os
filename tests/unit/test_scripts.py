"""WP-1/2/3/5/6/7 unit tests with the verified fixtures of the v6 upgrade spec."""
import copy
import os
import shutil
import subprocess
import sys

import pytest

import build_manifest as bm
import common as c
import confidence as cf
import quality_gate as qg
import route as rt
import utility_test as ut
import validate_manifest as vm
from conftest import ROOT

S = os.path.join(ROOT, "scripts")


def run(script, *a):
    return subprocess.run([sys.executable, os.path.join(S, script), *a], capture_output=True, text=True)


# ---------------- WP-1 common + validate_manifest ----------------
def test_normalize_persian():
    assert c.normalize("ي‌ك  X") == "ی ک x"


@pytest.mark.parametrize("text,phrase,hit", [
    ("آب را بجوشانید", "آب", True), ("آب‌ها کم است", "آب", True), ("در آبان", "آب", False),
    ("رنگ آبی", "آب", False), ("sovereign guarantees issued", "sovereign guarantee", True),
    ("pegged", "peg", False), ("a currency peg.", "peg", True)])
def test_phrase_boundaries(text, phrase, hit):
    assert c.has_phrase(c.normalize(text), phrase) is hit


def test_dedup_gaps():
    assert c.dedup_gaps(["GFN table.", "gfn  table", "REER"]) == ["GFN table.", "REER"]


def test_settings_defaults_and_override(manifest):
    s = c.settings(manifest)
    assert s["confidence_constants"]["frag_factor"] == 0.92 and s["mode"] == "full"
    assert c.settings({"settings": {"confidence_constants": {"gap_cap": 0.2}}})["confidence_constants"]["fail_factor"] == 0.85


def test_manifest_valid_and_counts():
    f, st = vm.validate(c.MANIFEST, strict=True)
    assert f == [] and st == {"modules": 56, "libraries": 1, "data_packs": st["data_packs"], "module_tags": 578}


def _copy_repo_manifest(tmp_path, mutate):
    m = c.load_manifest()
    mutate(m)
    p = tmp_path / "manifest.yaml"
    p.write_text(c.dump_yaml(m), encoding="utf-8")
    return str(p)


def test_m4_duplicate_tag(tmp_path):
    def mut(m):
        m["modules"][1]["owned_tags"].append(m["modules"][0]["owned_tags"][0])
    f, _ = vm.validate(_copy_repo_manifest(tmp_path, mut), root=ROOT)
    assert "M4" in {x["code"] for x in f}


def test_m4_master_tag_collision(tmp_path):
    f, _ = vm.validate(_copy_repo_manifest(tmp_path, lambda m: m["modules"][0]["owned_tags"].append("LEGAL_CONSTRAINT")), root=ROOT)
    assert "M4" in {x["code"] for x in f}


def test_m3_missing_path(tmp_path):
    f, _ = vm.validate(_copy_repo_manifest(tmp_path, lambda m: m["modules"][0].update(path="./modules/nope/MODULE.md")), root=ROOT)
    assert "M3" in {x["code"] for x in f}


def test_m2_m5_m6_m8_m13(tmp_path):
    def mut(m):
        m["modules"].append(copy.deepcopy(m["modules"][0]))
        m["modules"][-1]["owned_tags"] = []
        m["libraries"][0]["owned_tags"] = ["X_TAG"]
        m["modules"][2]["triggers"] = []
        m["modules"][3]["user_description"] = ""
        m["settings"]["mode"] = "turbo"
    got = {x["code"] for x in vm.validate(_copy_repo_manifest(tmp_path, mut), root=ROOT)[0]}
    assert {"M2", "M5", "M6", "M8", "M13"} <= got


def test_m1_unparseable(tmp_path):
    p = tmp_path / "manifest.yaml"
    p.write_text("modules: [", encoding="utf-8")
    assert vm.validate(str(p), root=ROOT)[0][0]["code"] == "M1"


def test_validate_cli_exit_codes(tmp_path):
    assert run("validate_manifest.py").returncode == 0
    p = _copy_repo_manifest(tmp_path, lambda m: m["modules"][1]["owned_tags"].append(m["modules"][0]["owned_tags"][0]))
    r = run("validate_manifest.py", "--manifest", p)
    assert r.returncode == 1 and '"M4"' in r.stdout
    assert run("validate_manifest.py", "--manifest", str(tmp_path / "none.yaml")).returncode == 2


# ---------------- WP-2 build_manifest ----------------
def test_build_check_clean():
    r = run("build_manifest.py", "--check")
    assert r.returncode == 0, r.stdout


def test_index_size_and_freshness():
    idx = os.path.join(ROOT, "manifest.index.yaml")
    assert os.path.getsize(idx) <= bm.INDEX_MAX
    assert c.load_yaml(idx)["generated_from_sha256"] == c.sha256_file(c.MANIFEST)


def test_digest_short():
    t = "word " * 60
    d = bm.digest_short(t, 40)
    assert len(d) <= 40 and d.endswith("…") and not d[:-1].endswith(" ")


def test_stale_detected_in_copy(tmp_path):
    for f in ("manifest.yaml", "manifest.index.yaml", "README.md"):
        shutil.copy(os.path.join(ROOT, f), tmp_path / f)
    os.symlink(os.path.join(ROOT, "modules"), tmp_path / "modules")
    os.symlink(os.path.join(ROOT, "libraries"), tmp_path / "libraries")
    txt = (tmp_path / "manifest.yaml").read_text(encoding="utf-8").replace("router_confidence_threshold: 0.60",
                                                                          "router_confidence_threshold: 0.61")
    (tmp_path / "manifest.yaml").write_text(txt, encoding="utf-8")
    r = run("build_manifest.py", "--manifest", str(tmp_path / "manifest.yaml"), "--check")
    assert r.returncode == 1 and "index" in r.stdout


# ---------------- WP-3 route ----------------
def test_route_customs_top3(manifest):
    doc = "New customs valuation rules, tariff schedule, single window and rules of origin at the border."
    names = [x["name"] for x in rt.route(doc, "", manifest)["candidates"]][:3]
    assert "customs-trade-facilitation" in names


def test_route_persian_semiconductor(manifest):
    doc = "لایحه: یارانهٔ نیمه‌هادی با ضمانت دولتی و ارز ثابت برای شرکت دولتی."
    names = {x["name"] for x in rt.route(doc, "", manifest)["candidates"]}
    assert {"macro-fiscal-dsa", "monetary-trilemma"} <= names


def test_route_recipe_no_candidates(manifest):
    doc = "طرز تهیه آش: آب را بجوشانید، نمک و سبزی اضافه کنید و در آبان ماه با نان سرو کنید."
    out = rt.route(doc, "", manifest)
    assert out["candidates"] == [] and out["router_fallback"]


def test_route_sorted_and_threshold(manifest, settings):
    out = rt.route("budget deficit sovereign debt bond inflation central bank exchange rate tariff customs", "", manifest)
    sc = [(-x["score"], x["name"]) for x in out["candidates"]]
    assert sc == sorted(sc) and all(x["score"] >= settings["min_route_score"] for x in out["candidates"])


@pytest.mark.parametrize("req,mode", [("خلاصه بده", "quick"), ("تحلیل کامل بده", "full"),
                                      ("تحلیل استاندارد بده", "standard"), ("بررسی کن", "full"),
                                      ("این سند فوری است", "full"), ("quick scan please", "quick")])
def test_mode_selection(manifest, req, mode):
    assert rt.select_mode(req, manifest)[0] == mode


def test_mode_default_from_settings(manifest):
    m = copy.deepcopy(manifest)
    m["settings"]["mode"] = "standard"
    assert rt.select_mode("بررسی کن", m)[0] == "standard"


def test_route_caps_and_budget(manifest):
    out = rt.route("x", "خلاصه بده", manifest)
    assert out["primary_cap"] == 5 and out["invocation_budget"] == 12
    out = rt.route("x", "تحلیل استاندارد", manifest)
    assert out["primary_cap"] == 6 and out["invocation_budget"] == 24


def test_route_output_size(manifest):
    doc = open(os.path.join(ROOT, "tests/golden/golden-1-semiconductor/input.md"), encoding="utf-8").read()
    r = run("route.py", "--doc", os.path.join(ROOT, "tests/golden/golden-1-semiconductor/input.md"))
    assert r.returncode == 0 and len(r.stdout.encode()) <= 12 * 1024 and doc


def test_route_show():
    r = run("route.py", "--show", "macro-fiscal-dsa", "--json")
    assert r.returncode == 0 and '"owned_tags"' in r.stdout
    assert run("route.py", "--show", "nope").returncode == 2


# ---------------- WP-5 confidence ----------------
def M(name, c_, role="primary", status="COMPLETE", ex="normal", spec=False):
    return {"name": name, "role": role, "status": status, "execution": ex, "confidence": c_, "speculative_only": spec}


FIX_A = {"modules": [M("a", .8), M("b", .7), M("c", .6, "chained", ex="simulated"), M("d", 0, "chained", "MODULE_FAILED")],
         "contradictions": {"unresolved": 1, "resolved": 1}, "data_gaps": ["g1", "g2", "g3", "g4"],
         "unresolved_linkages": 1, "fragile_clusters": 1}


def test_conf_fixture_a(settings):
    r = cf.compute(FIX_A, settings)
    assert round(r["C0"], 4) == 0.72 and round(r["C"], 4) == 0.4196 and r["band"] == "LOW"
    f = r["factors"]
    assert (round(f["contradictions"], 3), f["gaps"], f["failed"], f["links"], f["fragility"]) == (0.873, 0.88, 0.85, 0.97, 0.92)
    assert r["ledger"] == ("0.42 (LOW) — base 0.72 × contradictions 0.87 × gaps 0.88 × failed 0.85 "
                           "× links 0.97 × fragility 0.92")


def test_conf_fixture_b(settings):
    r = cf.compute({"modules": [M("a", .9), M("b", .8)]}, settings)
    assert round(r["C"], 2) == 0.85 and r["band"] == "HIGH" and r["ledger"] == "0.85 (HIGH) — base 0.85"


def test_conf_fixture_c(settings):
    r = cf.compute({"modules": [M("a", .9), M("b", .8)], "hard_caps": [{"reason": "phase45_fragile"}]}, settings)
    assert r["band"] == "MEDIUM" and r["band_uncapped"] == "HIGH" and "caps: MEDIUM (phase45_fragile)" in r["ledger"]


def test_conf_fixture_d(settings):
    r = cf.compute({"modules": [M("a", .9, spec=True), M("b", .8)]}, settings)
    assert round(r["C"], 4) == 0.55 and r["band"] == "MEDIUM"


def test_conf_fixture_e(settings):
    r = cf.compute({"modules": [M("a", .9, ex="degraded")]}, settings)
    assert r["C"] == 0.5 and r["band"] == "MEDIUM"


def test_conf_fixture_f_quick_cap(settings):
    r = cf.compute({"modules": [M("a", .9), M("b", .8)], "hard_caps": [{"reason": "quick_mode"}]}, settings)
    assert r["band"] == "MEDIUM"


def test_conf_band_from_unrounded(settings):
    # 0.7496 rounds to 0.75 but is MEDIUM
    r = cf.compute({"modules": [M("a", .7496)]}, settings)
    assert r["band"] == "MEDIUM" and r["ledger"].startswith("0.75 (MEDIUM)")


def test_conf_gap_cap_and_dedup(settings):
    r = cf.compute({"modules": [M("a", .8)], "data_gaps": [f"gap {i}" for i in range(20)] + ["GAP 1"]}, settings)
    assert r["counts"]["G"] == 20 and r["factors"]["gaps"] == pytest.approx(0.70)


def test_conf_defer_and_errors(settings):
    r = cf.compute({"modules": [M("a", .8)], "hard_caps": [{"reason": "defer"}]}, settings)
    assert r["ledger"].endswith("verdict: Defer for Data")
    with pytest.raises(ValueError):
        cf.compute({"modules": [M("a", .8)], "hard_caps": [{"reason": "vibes"}]}, settings)
    with pytest.raises(ValueError):
        cf.compute({"modules": [M("a", 0, status="MODULE_FAILED")]}, settings)


def test_conf_cli(tmp_path):
    p = tmp_path / "run.yaml"
    p.write_text(c.dump_yaml(FIX_A), encoding="utf-8")
    r = run("confidence.py", str(p), "--ledger-only")
    assert r.returncode == 0 and r.stdout.startswith("0.42 (LOW)")


# ---------------- WP-6 utility ----------------
K = c.CRITERIA
W = {"w_" + k: v for k, v in zip(K, [.30, .10, .05, .10, .35, .10])}
A = dict(zip(K, [.6, .2, .4, .1, .7, .3]))
B1 = dict(zip(K, [.1, .5, .2, .6, .2, .5]))


def test_counter_vector_rank_reversal():
    w, _ = ut.parse_weights(W)
    wc = ut.counter_vector(w, "rank_reversal")
    assert wc == {"sovereignty": .10, "worker_welfare": .30, "geopolitical_alignment": .35,
                  "distributive_justice": .10, "growth": .05, "stability": .10}


def test_utility_f1(settings):
    o = ut.run({"weights": W, "options": {"A": A, "B": B1}}, settings)
    w, wc = o["weights"], o["counter_vector"]
    assert (round(ut.U(A, w), 4), round(ut.U(B1, w), 4), round(ut.U(A, wc), 4), round(ut.U(B1, wc), 4)) == \
        (0.505, 0.27, 0.335, 0.35)
    assert o["label"] == "ROBUST" and round(o["lambda_star"], 2) == 0.94 and o["k_star"] == "growth"
    assert "growth: weight 0.35 → 0.05" in o["sentence_en"] and "= 0.50" in o["sentence_en"]


def test_utility_f2(settings):
    B2 = dict(B1, growth=0.85)
    o = ut.run({"weights": W, "options": {"A": A, "B": B2}}, settings)
    assert round(ut.U(B2, o["weights"]), 4) == 0.4975 and round(ut.U(B2, o["counter_vector"]), 4) == 0.3825
    assert o["label"] == "FRAGILE" and round(o["lambda_star"], 5) == 0.13636 and o["k_star"] == "sovereignty"


def test_utility_f3_vacuous(settings):
    o = ut.run({"weights": {"w_" + k: 1 / 6 for k in K}, "options": {"A": A, "B": B1}}, settings)
    flips = [f for f in o["perturbation"] if f["flips"]]
    assert o["label"] == "VACUOUS" and [f["criterion"] for f in flips] == ["distributive_justice"]
    assert flips[0]["utilities"] == {"A": 0.3576, "B": 0.3727}


def test_utility_convergent(settings):
    o = ut.run({"weights": W, "options": {"A": A, "B": {k: -0.5 for k in K}}}, settings)
    assert o["status"] == "CONVERGENT" and o["label"] == "ROBUST"


def test_utility_missing_score_errors(settings):
    with pytest.raises(ValueError):
        ut.run({"weights": W, "options": {"A": A, "B": {"growth": 0.1}}}, settings)


def test_utility_system_estimate_grid(settings):
    spec = {"weights": W, "options": {"A": A, "B": {"growth": 0.1}}, "system_estimate": True,
            "estimates": {"B": {k: 0.0 for k in K if k != "growth"}}}
    assert ut.run(spec, settings)["system_estimates"]
    spec["estimates"]["B"]["stability"] = 0.3
    with pytest.raises(ValueError):
        ut.run(spec, settings)


def test_utility_sources_weighted_mean(settings):
    spec = {"weights": W, "options": {"A": A, "B": dict(B1)},
            "sources": [{"option": "B", "criterion": "growth", "score": 0.2, "module_confidence": 0.5},
                        {"option": "B", "criterion": "growth", "score": 0.8, "module_confidence": 1.0}]}
    ut.run(spec, settings)
    opts, _ = ut.build_scores(spec, K)
    assert opts["B"]["growth"] == pytest.approx(0.6)


def test_utility_seven_criteria_and_renorm(settings):
    w7 = dict(W, w_environmental_sustainability=0.5)
    o = ut.run({"weights": w7, "options": {"A": dict(A, environmental_sustainability=-0.5),
                                           "B": dict(B1, environmental_sustainability=0.5)}}, settings)
    assert o["renormalized"] and abs(sum(o["weights"].values()) - 1) < 1e-9


def test_utility_complement(settings):
    s = dict(settings, counter_vector_method="complement")
    o = ut.run({"weights": W, "options": {"A": A, "B": B1}}, s)
    assert abs(sum(o["counter_vector"].values()) - 1) < 1e-9


def test_utility_cli_markdown(tmp_path):
    p = tmp_path / "o.yaml"
    p.write_text(c.dump_yaml({"weights": W, "options": {"A": A, "B": dict(B1, growth=0.85)}}), encoding="utf-8")
    r = run("utility_test.py", str(p), "--markdown", "--lang", "en")
    assert r.returncode == 0 and "| option | U(w) |" in r.stdout and "**FRAGILE**" in r.stdout


# ---------------- WP-7 quality gate ----------------
def test_qg_edu_memo_draft(manifest):
    md = open(os.path.join(ROOT, "tests/golden/golden-0-edu/memo.md"), encoding="utf-8").read()
    out = qg.gate(md, manifest)
    assert out["draft_incomplete"] and {"QG11", "QG12"} <= set(out["failed"]) and out["total"] == 23


def test_qg_parse_persian_numbers():
    h, s, o = qg.parse("**MODE:** FULL\n## ۳٫۵ x\nt\n## CHECKLIST\n- a")
    assert "3.5" in s and "CHECKLIST" in s and h["MODE"] == "FULL"


def test_qg21_ignores_acronyms(manifest):
    md = "**MODE:** QUICK_SCAN\n## 0. x\nOECD and NATO and MEDIUM.\n## 1. y\nok\n## 10. g\n| a | b |\n|---|---|\n| x | y |\n"
    assert qg.gate(md, manifest)["items"]["QG21"]["status"] in ("PASS", "FAIL")
    assert "raw codes []" in qg.gate(md, manifest)["items"]["QG21"]["detail"]


def test_qg21_flags_raw_tag(manifest):
    md = "## 0. x\nThe DEBT_DIVERGING risk.\n## 1. y\n"
    assert "DEBT_DIVERGING" in qg.gate(md, manifest)["items"]["QG21"]["detail"]


def test_qg_cli_exit():
    r = run("quality_gate.py", "--memo", os.path.join(ROOT, "tests/golden/golden-0-edu/memo.md"))
    assert r.returncode == 1 and "DRAFT_INCOMPLETE" in r.stdout
