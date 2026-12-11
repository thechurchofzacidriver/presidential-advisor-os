"""Structural grade of a model-produced memo against a golden case's expected.yaml."""
import argparse, json, subprocess, sys
from pathlib import Path
import yaml
ROOT = Path(__file__).resolve().parents[2]

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("memo"); ap.add_argument("--case", required=True)
    a = ap.parse_args()
    case = Path(a.case); e = yaml.safe_load((case / "expected.yaml").read_text()) or {}
    memo = Path(a.memo).read_text(encoding="utf-8"); res = {}
    if e.get("verdict_in"):
        res["verdict"] = any(v in memo for v in e["verdict_in"])
    for group in (e.get("tags_expected") or {}).values():
        for t in group:
            res[f"tag:{t}"] = t in memo
    if e.get("quality_gate"):
        out = subprocess.run([sys.executable, str(ROOT / "scripts/quality_gate.py"), "--memo", a.memo,
                              "--mode", e.get("mode", "full")], capture_output=True, text=True).stdout
        res["quality_gate"] = e["quality_gate"] in out
    print(json.dumps({"case": case.name, "checks": res, "passed": sum(res.values()), "total": len(res)}, indent=2))
    return 0 if all(res.values()) else 1

if __name__ == "__main__":
    sys.exit(main())
