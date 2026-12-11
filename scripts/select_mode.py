#!/usr/bin/env python3
"""v5.3-compatible wrapper around route.py (kept for existing callers).

Usage: python3 scripts/select_mode.py "<user request>" [--doc document.md]
Prints JSON: mode, matched trigger, candidate primary modules truncated to the mode's primary cap,
router_fallback. New code should call scripts/route.py directly.
"""
import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as c  # noqa: E402
import route as r  # noqa: E402

load_manifest = c.load_manifest


def select_mode(request, manifest):
    return r.select_mode(request, manifest)


def route(request, document="", manifest=None):
    out = r.route(document, request, manifest or c.load_manifest(), top=50)
    names = [x["name"] for x in out["candidates"]]
    if out["primary_cap"]:
        names = names[: out["primary_cap"]]
    return {"mode": out["mode"], "matched_trigger": out["mode_trigger"], "candidate_modules": names,
            "router_fallback": not names}


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("request")
    ap.add_argument("--doc")
    a = ap.parse_args()
    doc = c.read_text(a.doc) if a.doc else ""
    print(json.dumps(route(a.request, doc), ensure_ascii=False, indent=2))
