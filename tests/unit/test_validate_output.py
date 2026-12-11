"""WP-4: contract C1–C8 (one positive + negatives per code), downgrades, genealogy G1–G4, invariance."""
import os
import subprocess
import sys

import pytest

import validate_output as vo
from conftest import FIX, ROOT


def codes(out, name, manifest, env=None):
    f, w, d = vo.check(out, name, manifest, env)
    return {x["code"] for x in f}, w, d


def test_valid_fiscal_passes(fiscal, manifest):
    f, w, d = codes(fiscal, "macro-fiscal-dsa", manifest)
    assert f == set() and d == []


def test_valid_legal_passes(legal, manifest):
    assert codes(legal, "legal-constitutional-engine", manifest)[0] == set()


# C1
def test_c1_wrong_module_name(fiscal, manifest):
    assert "C1_MALFORMED" in codes(fiscal, "monetary-trilemma", manifest)[0]


def test_c1_extra_key(fiscal, manifest):
    fiscal["opinion"] = "approve"
    assert "C1_MALFORMED" in codes(fiscal, "macro-fiscal-dsa", manifest)[0]


def test_c1_bad_status(fiscal, manifest):
    fiscal["status"] = "DONE"
    assert "C1_MALFORMED" in codes(fiscal, "macro-fiscal-dsa", manifest)[0]


def test_c1_option_score_key_not_in_vector(fiscal, manifest):
    fiscal["conditional_recommendation"] = {
        "statement": "Given target_utility, A dominates B", "flip_condition": "w_growth > 0.4",
        "option_scores": {"A": {"growth": 0.5, "happiness": 0.2}, "B": {"growth": 0.1}}}
    assert "C1_MALFORMED" in codes(fiscal, "macro-fiscal-dsa", manifest)[0]


def test_optional_field_allowed(manifest):
    o = vo.c.load_yaml(os.path.join(FIX, "fiscal_valid.yaml"))["module_output"]
    o["data_requests"] = ["GFN table — Ministry of Finance"]
    assert codes(o, "macro-fiscal-dsa", manifest)[0] == set()


# C2
@pytest.mark.parametrize("val", [None, 1.2, -0.1, "high", True])
def test_c2_bad_confidence(fiscal, manifest, val):
    fiscal["confidence"] = val
    assert "C2_NO_CONFIDENCE" in codes(fiscal, "macro-fiscal-dsa", manifest)[0]


# C3
def test_c3_tag_without_support(fiscal, manifest):
    for e in fiscal["evidence"]:
        e["supports"] = []
    assert "C3_NO_EVIDENCE" in codes(fiscal, "macro-fiscal-dsa", manifest)[0]


def test_c3_empty_evidence(fiscal, manifest):
    fiscal["evidence"] = []
    assert "C3_NO_EVIDENCE" in codes(fiscal, "macro-fiscal-dsa", manifest)[0]


def test_c3_as_of_only_support(fiscal, manifest):
    fiscal["evidence"] = [{"quote": "WDI debt 61%", "location": "pack", "type": "benchmark", "as_of": "2024",
                           "supports": ["CONTINGENT_OFF_BALANCE"]}]
    assert "C3_NO_EVIDENCE" in codes(fiscal, "macro-fiscal-dsa", manifest)[0]


def test_c3_insufficient_needs_gaps(fiscal, manifest):
    fiscal.update(status="INSUFFICIENT_EVIDENCE", tags=[], evidence=[], data_gaps=[])
    assert "C3_NO_EVIDENCE" in codes(fiscal, "macro-fiscal-dsa", manifest)[0]


def test_c3_insufficient_with_gaps_ok(fiscal, manifest):
    fiscal.update(status="INSUFFICIENT_EVIDENCE", tags=[], evidence=[], data_gaps=["no debt table"])
    assert codes(fiscal, "macro-fiscal-dsa", manifest)[0] == set()


# C4
def test_c4_foreign_tag(fiscal, manifest):
    fiscal["tags"].append("RESERVE_THIN")
    fiscal["evidence"][0]["supports"].append("RESERVE_THIN")
    assert "C4_UNAUTHORIZED_TAG" in codes(fiscal, "macro-fiscal-dsa", manifest)[0]


def test_c4_master_tag(fiscal, manifest):
    fiscal["tags"].append("LEGAL_CONSTRAINT")
    fiscal["evidence"][0]["supports"].append("LEGAL_CONSTRAINT")
    assert "C4_UNAUTHORIZED_TAG" in codes(fiscal, "macro-fiscal-dsa", manifest)[0]


# C5
def test_c5_missing_system_flag(legal, manifest):
    legal.pop("system_flag")
    assert "C5_MISSING_REQUIRED_FIELD" in codes(legal, "legal-constitutional-engine", manifest)[0]


def test_c5_missing_global_priors(fiscal, manifest):
    fiscal["epistemic_priors"] = []
    assert "C5_MISSING_REQUIRED_FIELD" in codes(fiscal, "macro-fiscal-dsa", manifest)[0]


# C6
def test_c6_computed_without_inputs(fiscal, manifest):
    fiscal["evidence"][1].pop("inputs")
    fiscal["evidence"][1]["quote"] = "about 5% of GDP"
    assert "C6_UNTRACEABLE_NUMBER" in codes(fiscal, "macro-fiscal-dsa", manifest)[0]


def test_c6_weak_trace_warning(fiscal, manifest):
    fiscal["evidence"][1].pop("inputs")
    f, w, _ = codes(fiscal, "macro-fiscal-dsa", manifest)
    assert f == set() and any(x["code"] == "C6_WEAK_TRACE" for x in w)


def test_c6_document_with_as_of(fiscal, manifest):
    fiscal["evidence"][0]["as_of"] = "2025-01-01"
    assert "C6_UNTRACEABLE_NUMBER" in codes(fiscal, "macro-fiscal-dsa", manifest)[0]


def test_c6_benchmark_without_as_of(fiscal, manifest):
    fiscal["evidence"].append({"quote": "peer median 45%", "location": "lib", "type": "benchmark", "supports": []})
    assert "C6_UNTRACEABLE_NUMBER" in codes(fiscal, "macro-fiscal-dsa", manifest)[0]


# C7
def test_c7_too_few_priors(fiscal, manifest):
    fiscal["epistemic_priors"] = fiscal["epistemic_priors"][:1]
    assert "C7_EPISTEMIC_PRIORS" in codes(fiscal, "macro-fiscal-dsa", manifest)[0]


def test_c7_empty_field(fiscal, manifest):
    fiscal["epistemic_priors"][0]["source_of_assumption"] = ""
    assert "C7_EPISTEMIC_PRIORS" in codes(fiscal, "macro-fiscal-dsa", manifest)[0]


@pytest.mark.parametrize("bad", ["If the policy fails", "if conditions change", "اگر شرایط تغییر کند"])
def test_c7_blocklisted_falsifier(fiscal, manifest, bad):
    fiscal["epistemic_priors"][0]["falsifiable_by"] = bad
    assert "C7_EPISTEMIC_PRIORS" in codes(fiscal, "macro-fiscal-dsa", manifest)[0]


# C8
GOOD_CR = {"statement": "Given target_utility, Option A dominates Option B because growth weighs 0.35",
           "option_scores": {"A": {"growth": 0.6, "stability": 0.2}, "B": {"growth": 0.1, "stability": 0.4}},
           "flip_condition": "w_stability above 0.45"}


def test_c8_valid_block(fiscal, manifest):
    fiscal["conditional_recommendation"] = dict(GOOD_CR)
    assert codes(fiscal, "macro-fiscal-dsa", manifest)[0] == set()


def test_c8_unconditioned_statement(fiscal, manifest):
    fiscal["conditional_recommendation"] = dict(GOOD_CR, statement="Option A is clearly better")
    assert "C8_UNCONDITIONAL_RECOMMENDATION" in codes(fiscal, "macro-fiscal-dsa", manifest)[0]


def test_c8_score_out_of_range(fiscal, manifest):
    fiscal["conditional_recommendation"] = dict(GOOD_CR, option_scores={"A": {"growth": 1.5}, "B": {"growth": 0}})
    assert "C8_UNCONDITIONAL_RECOMMENDATION" in codes(fiscal, "macro-fiscal-dsa", manifest)[0]


def test_c8_single_option(fiscal, manifest):
    fiscal["conditional_recommendation"] = dict(GOOD_CR, option_scores={"A": {"growth": 0.5}})
    assert "C8_UNCONDITIONAL_RECOMMENDATION" in codes(fiscal, "macro-fiscal-dsa", manifest)[0]


def test_c8_missing_flip(fiscal, manifest):
    fiscal["conditional_recommendation"] = dict(GOOD_CR, flip_condition="")
    assert "C8_UNCONDITIONAL_RECOMMENDATION" in codes(fiscal, "macro-fiscal-dsa", manifest)[0]


def test_c8_envelope_seven_criteria(fiscal, manifest):
    cr = dict(GOOD_CR, option_scores={"A": {"environmental_sustainability": 0.5}, "B": {"environmental_sustainability": 0}})
    fiscal["conditional_recommendation"] = cr
    env = {"target_utility": {"w_growth": 0.5, "w_environmental_sustainability": 0.5}}
    assert codes(fiscal, "macro-fiscal-dsa", manifest, env)[0] == set()


# downgrade & warnings
def test_causal_without_falsifier_downgraded(fiscal, manifest, settings):
    fiscal["evidence"][1]["falsifier"] = "if conditions change"
    f, _, d = codes(fiscal, "macro-fiscal-dsa", manifest)
    assert f == set() and d == [{"item": "evidence[1]", "cap": settings["falsifier_missing_confidence_cap"],
                                 "label": "SPECULATIVE"}]


def test_unknown_linkage_warning(fiscal, manifest):
    fiscal["linkages"].append({"module": "astrology-engine", "reason": "x"})
    assert any(w["code"] == "UNKNOWN_LINKAGE" for w in codes(fiscal, "macro-fiscal-dsa", manifest)[1])


def test_falsifier_validity():
    assert vo.falsifier_valid("Reserves fall below 3 months of imports by Q4 2027", [])
    assert not vo.falsifier_valid("it may be wrong", [])


# genealogy
GOOD_G = {"term": "efficiency", "institutional_origin": "OECD budgeting standard (source: document §2)",
          "historical_context": "1990s NPM reforms (source: library)",
          "beneficiaries_of_current_definition": ["Ministry of Finance — lowers reporting cost"],
          "alternative_definitions": ["outcome per rial at decile 1–3", "unit cost per enrolled pupil"]}


def test_genealogy_valid():
    assert vo.check_genealogy(GOOD_G)[0]["valid"]


@pytest.mark.parametrize("mut,code", [
    (lambda g: g.pop("historical_context"), "G1"),
    (lambda g: g.update(beneficiaries_of_current_definition=["Ministry of Finance"]), "G2"),
    (lambda g: g.update(beneficiaries_of_current_definition=["Elites — they want to keep power"]), "G2"),
    (lambda g: g.update(alternative_definitions=["x", "x"]), "G3"),
    (lambda g: g.update(institutional_origin="The World Bank invented it"), "G4"),
])
def test_genealogy_failures(mut, code):
    g = dict(GOOD_G)
    mut(g)
    assert code in {f["code"] for f in vo.check_genealogy(g)[0]["failures"]}


def test_genealogy_unknown_origin_allowed():
    assert vo.check_genealogy(dict(GOOD_G, institutional_origin="UNKNOWN"))[0]["valid"]


# invariance (utility leak)
def test_invariance_detects_leak(fiscal):
    b = dict(fiscal, confidence=0.6)
    assert vo.invariance(fiscal, b)


def test_invariance_allows_recommendation_change(fiscal):
    b = dict(fiscal, conditional_recommendation=GOOD_CR)
    assert vo.invariance(fiscal, b) == []


# CLI
def run(*a):
    return subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "validate_output.py"), *a],
                          capture_output=True, text=True)


def test_cli_emit_rejection(tmp_path, fiscal):
    fiscal["confidence"] = None
    p = tmp_path / "o.yaml"
    p.write_text(vo.c.dump_yaml(fiscal), encoding="utf-8")
    r = run("--module", "macro-fiscal-dsa", "--output", str(p), "--emit-rejection", "--attempt", "2")
    assert r.returncode == 1
    rej = vo.c.json.loads(r.stdout)["contract_rejection"]
    assert rej["attempt"] == 2 and rej["failures"][0]["code"] == "C2_NO_CONFIDENCE"
    assert rej["instruction"].startswith("Re-emit the full module_output")


def test_cli_batch_boilerplate(tmp_path, fiscal, manifest):
    for name in ("macro-fiscal-dsa", "monetary-trilemma", "industrial-diagnostics"):
        o = dict(fiscal, module=name, tags=[], linkages=[])
        for e in o["evidence"]:
            e["supports"] = []
        (tmp_path / f"{name}.yaml").write_text(vo.c.dump_yaml(o), encoding="utf-8")
    r = run("--batch", str(tmp_path))
    out = vo.c.json.loads(r.stdout)
    assert r.returncode == 0 and len(out["boilerplate_priors"]) == 2


def test_cli_malformed_yaml(tmp_path):
    p = tmp_path / "bad.yaml"
    p.write_text("module: [unclosed", encoding="utf-8")
    r = run("--module", "macro-fiscal-dsa", "--output", str(p))
    assert r.returncode == 1 and "C1_MALFORMED" in r.stdout
