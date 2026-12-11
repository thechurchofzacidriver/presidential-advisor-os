#!/usr/bin/env python3
"""Deterministic reference for the v5.3 Mode Router (SKILL.md §0).

Usage: python3 scripts/select_mode.py "<user request>" [--doc document.md]
Prints JSON: mode, matched trigger, candidate primary modules (lexical pre-screen only).
The Master still does the semantic Layer-1/2 routing of §4; this script only fixes the
mode decision and the quick-mode cap so they are testable.
"""
import argparse, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
try:
    import yaml
except ImportError:
    sys.exit("error: وابستگی نصب نیست: PyYAML (pip install pyyaml)")


def load_manifest(path=os.path.join(HERE, "..", "manifest.yaml")):
    with open(path, encoding="utf-8") as f:
        return yaml.safe_load(f)


def _norm(t):
    return re.sub(r"[‌\s]+", " ", t.replace("ي", "ی").replace("ك", "ک")).lower()


def _has(text, phrase):
    t, p = _norm(text), _norm(phrase)
    if re.fullmatch(r"[a-z0-9 \-]+", p):
        return re.search(r"(?<![a-z])" + re.escape(p) + r"(?![a-z])", t) is not None
    return p in t


def select_mode(request, manifest):
    if not manifest.get("mode_router", False):
        return "full", None
    q = manifest.get("quick_mode", {})
    for p in q.get("full_triggers", []):          # explicit full wins over quick
        if _has(request, p):
            return "full", p
    for p in q.get("request_triggers", []):
        if _has(request, p):
            return "quick", p
    return "full", None                            # ambiguous -> full


def prescreen(text, manifest, mode):
    scores = []
    for m in manifest["modules"]:
        hits = sum(1 for t in m.get("triggers", []) if _has(text, t))
        if hits:
            scores.append((hits, m["name"]))
    scores.sort(key=lambda x: (-x[0], x[1]))
    names = [n for _, n in scores]
    if mode == "quick":
        names = names[: manifest.get("quick_mode", {}).get("max_primary_modules", 5)]
    return names


def route(request, document="", manifest=None):
    manifest = manifest or load_manifest()
    mode, trig = select_mode(request, manifest)
    mods = prescreen(request + "\n" + document, manifest, mode)
    return {"mode": mode, "matched_trigger": trig, "candidate_modules": mods,
            "router_fallback": not mods}


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("request"); ap.add_argument("--doc")
    a = ap.parse_args()
    doc = open(a.doc, encoding="utf-8").read() if a.doc else ""
    print(json.dumps(route(a.request, doc), ensure_ascii=False, indent=2))
