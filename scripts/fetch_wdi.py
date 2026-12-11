"""Fill data_packs/wdi-mini from the World Bank API (network required; not run in CI)."""
import argparse, datetime, json, urllib.request
from pathlib import Path
import yaml
PACK = Path(__file__).resolve().parents[1] / "data_packs" / "wdi-mini"

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--countries", required=True); ap.add_argument("--from-year", type=int, default=2015)
    a = ap.parse_args()
    meta = yaml.safe_load((PACK / "PACK.yaml").read_text()); data = {}
    for c in a.countries.split(","):
        for ind in meta["indicators"]:
            url = f"https://api.worldbank.org/v2/country/{c}/indicator/{ind}?format=json&per_page=100&date={a.from_year}:2100"
            rows = json.load(urllib.request.urlopen(url, timeout=30))[1] or []
            data.setdefault(c, {})[ind] = {int(r["date"]): r["value"] for r in rows if r["value"] is not None}
    (PACK / meta["data_file"]).write_text(yaml.safe_dump(data, allow_unicode=True))
    meta.update(status="FILLED", retrieved=datetime.date.today().isoformat())
    (PACK / "PACK.yaml").write_text(yaml.safe_dump(meta, sort_keys=False))

if __name__ == "__main__":
    main()
