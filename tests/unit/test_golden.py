"""Data-driven checks over tests/golden/*/expected.yaml (v6)."""
import json
import subprocess
import sys
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[2]
GOLD = ROOT / "tests" / "golden"
CASES = sorted(p for p in GOLD.iterdir() if (p / "expected.yaml").exists())


def run(script, *args):
    r = subprocess.run([sys.executable, str(ROOT / "scripts" / script), *map(str, args)],
                       capture_output=True, text=True, cwd=ROOT)
    return r.returncode, r.stdout


def exp(case):
    return yaml.safe_load((case / "expected.yaml").read_text(encoding="utf-8")) or {}


@pytest.mark.parametrize("case", CASES, ids=lambda p: p.name)
def test_route(case):
    must = exp(case).get("route_script_must_include")
    if not must:
        pytest.skip("no routing expectation")
    _, out = run("route.py", "--doc", case / "input.md", "--json", "--no-catalog")
    names = [c["name"] for c in json.loads(out)["candidates"]]
    assert set(must) <= set(names), names


@pytest.mark.parametrize("case", CASES, ids=lambda p: p.name)
def test_confidence(case):
    e = exp(case).get("confidence")
    if not e or not (case / "run.yaml").exists():
        pytest.skip("no confidence expectation")
    _, out = run("confidence.py", case / "run.yaml")
    d = yaml.safe_load(out)
    assert round(d["C"], 2) == e["value"] and d["band"] == e["band"]


@pytest.mark.parametrize("case", CASES, ids=lambda p: p.name)
def test_quality_gate(case):
    e = exp(case)
    if e.get("quality_gate") is None or not (case / "memo.md").exists():
        pytest.skip("gate not run for this case")
    args = ["--memo", case / "memo.md", "--mode", e.get("mode", "full")]
    for flag, f in (("--run", "run.yaml"), ("--manual", "manual_checks.yaml")):
        if (case / f).exists():
            args += [flag, case / f]
    _, out = run("quality_gate.py", *args)
    assert e["quality_gate"] in out


def test_fragile_label_in_bottom_line():
    memo = (GOLD / "golden-6-fragile" / "memo.md").read_text(encoding="utf-8")
    bl = memo.split("## 1.")[1].split("\n## ")[0]
    assert "FRAGILE" in bl


def test_utility_golden6():
    _, out = run("utility_test.py", GOLD / "golden-6-fragile" / "options.yaml")
    d = yaml.safe_load(out)
    e = exp(GOLD / "golden-6-fragile")["utility"]
    assert d["label"] == e["label"] and d["k_star"] == e["k_star"]
    assert abs(d["lambda_star"] - e["lambda_star"]) < 1e-4


def test_defer_memo_short():
    memo = (GOLD / "golden-4-defer" / "memo.md").read_text(encoding="utf-8")
    assert "Defer for Data" in memo and "## 2." not in memo
    t = yaml.safe_load((GOLD / "golden-4-defer" / "run.yaml").read_text())["triage_record"]
    assert t["data_integrity"]["score"] <= 2 and t["reversibility"] == "IRREVERSIBLE"


@pytest.mark.parametrize("fname,valid", [("provenance_valid.yaml", True), ("provenance_invalid.yaml", False)])
def test_genealogy_golden5(fname, valid):
    _, out = run("validate_output.py", "--genealogy", GOLD / "golden-5-genealogy" / fname)
    g = json.loads(out)["genealogy"][0]
    assert g["valid"] is valid
    if not valid:
        assert {f["code"] for f in g["failures"]} == {"G2", "G4"}


def test_render_checklist_golden0(tmp_path):
    o = tmp_path / "c.md"
    code, _ = run("render_memo.py", "--input", GOLD / "golden-0-edu" / "memo.md", "--format", "checklist", "-o", o)
    assert code == 0 and o.read_text(encoding="utf-8").strip()


def test_render_escapes_script(tmp_path):
    src = tmp_path / "m.md"
    src.write_text("# MEMO\n\n## 1. THE BOTTOM LINE\n<script>alert(1)</script>\n", encoding="utf-8")
    o = tmp_path / "m.html"
    run("render_memo.py", "--input", src, "--format", "html", "-o", o)
    assert "<script>alert(1)</script>" not in o.read_text(encoding="utf-8")
