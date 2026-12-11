"""List data packs or read one value. Values carry source + retrieval date; an empty pack returns DATA_GAP."""
import argparse, sys
from pathlib import Path
import yaml
ROOT = Path(__file__).resolve().parents[1] / "data_packs"

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("list")
    g = sub.add_parser("get"); g.add_argument("pack"); g.add_argument("country"); g.add_argument("indicator"); g.add_argument("year")
    a = ap.parse_args()
    if a.cmd == "list":
        for p in sorted(ROOT.glob("*/PACK.yaml")):
            m = yaml.safe_load(p.read_text()); print(f"{m['name']}\t{m['status']}\t{m['source']}")
        return 0
    meta = yaml.safe_load((ROOT / a.pack / "PACK.yaml").read_text())
    f = ROOT / a.pack / meta["data_file"]
    if meta["status"] == "EMPTY" or not f.exists():
        print(f"DATA_GAP: pack {a.pack} is empty"); return 1
    v = (yaml.safe_load(f.read_text()) or {}).get(a.country, {}).get(a.indicator, {}).get(int(a.year))
    if v is None:
        print("DATA_GAP"); return 1
    print(f"{v}\t(source: {meta['source']}; retrieved {meta['retrieved']})"); return 0

if __name__ == "__main__":
    sys.exit(main())
