#!/usr/bin/env python3
"""Deterministic routing pre-filter (SKILL.md §4 Layer 1) + mode selection (§0).

  route.py --doc FILE [--request TEXT] [--top 8] [--aliases scripts/routing_aliases.fa.yaml] [--json]
  route.py --show NAME            # full manifest entry for one module/library

Score per module = 2*min(distinct trigger hits, 10) + min(digest content-word overlap, 5); 0 without a trigger hit.
Only score >= settings.min_route_score becomes a candidate (default 4 ≈ two distinct trigger hits),
so one incidental word ("آب" in a recipe) never routes. Sorted by score desc, then name.
Matching uses word boundaries (Persian suffixes allowed: 'آب' matches 'آب‌ها', not 'آبان').
Persian text is additively expanded with English aliases.

Output (YAML by default, <= ~12 KB): mode, candidates (name, score, matched_triggers, digest_short),
libraries_matched, catalog (one line per module), settings_summary, router_fallback.
The Master still does the semantic sweep over `catalog` and the claim-level mapping (Layer 2);
a module missed here can be pulled in with --show NAME.
Exit: 0 ok, 2 usage/IO.
"""
import argparse
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as c  # noqa: E402
from build_manifest import digest_short  # noqa: E402

ALIASES = os.path.join(os.path.dirname(os.path.abspath(__file__)), "routing_aliases.fa.yaml")
STOP = set("the and of for to in on with a an or by from its is are be as at that this into under over "
           "evaluates tests positions policy policies analysis risk risks".split())


def load_aliases(path=ALIASES):
    try:
        return (c.load_yaml(path) or {}).get("aliases") or {}
    except OSError:
        return {}


def expand(text_norm, aliases):
    extra = []
    for fa, ens in aliases.items():
        if c.has_phrase(text_norm, fa):
            extra += [str(e) for e in ens]
    return text_norm + (" \n " + c.normalize(" ; ".join(extra)) if extra else "")


def select_mode(request, manifest):
    """Mode from the USER'S REQUEST only (never the document). Explicit full > standard > quick > default."""
    s = c.settings(manifest)
    if not manifest.get("mode_router", False):
        return "full", None
    q = manifest.get("quick_mode") or {}
    r = c.normalize(request or "")
    for mode, key in (("full", "full_triggers"), ("standard", "standard_triggers"), ("quick", "request_triggers")):
        for p in q.get(key) or []:
            if c.has_phrase(r, p):
                return mode, p
    return s.get("mode", "full"), None


def score_entries(text, manifest, aliases):
    t = expand(c.normalize(text), aliases)
    words = set(re.findall(r"[a-z][a-z\-]{3,}", t))
    res = []
    for m in manifest["modules"]:
        hits = sorted({tr for tr in m.get("triggers") or [] if c.has_phrase(t, tr)})
        dwords = {w for w in re.findall(r"[a-z][a-z\-]{3,}", c.normalize(m.get("digest", ""))) if w not in STOP}
        overlap = len(dwords & words)
        sc = 2 * min(len(hits), 10) + min(overlap, 5) if hits else 0   # digest overlap only refines a trigger hit
        res.append({"name": m["name"], "score": sc, "matched_triggers": hits,
                    "digest_short": digest_short(m.get("digest", ""), 120)})
    res.sort(key=lambda x: (-x["score"], x["name"]))
    libs = []
    for l in manifest.get("libraries") or []:
        hits = sorted({tr for tr in l.get("triggers") or [] if c.has_phrase(t, tr)})
        if hits:
            libs.append({"name": l["name"], "matched_triggers": hits})
    return res, libs


def route(doc, request="", manifest=None, top=8, aliases=None):
    manifest = manifest or c.load_manifest()
    aliases = load_aliases() if aliases is None else aliases
    s = c.settings(manifest)
    mode, trig = select_mode(request, manifest)
    scored, libs = score_entries((request or "") + "\n" + (doc or ""), manifest, aliases)
    cands = [x for x in scored if x["score"] >= s["min_route_score"]][:top]
    cap = {"quick": (manifest.get("quick_mode") or {}).get("max_primary_modules", 5),
           "standard": s["max_primary_modules"], "full": None}[mode]
    return {
        "mode": mode, "mode_trigger": trig, "primary_cap": cap,
        "invocation_budget": {"quick": s["quick_max_total_invocations"],
                              "standard": s["max_total_invocations"], "full": None}[mode],
        "candidates": cands, "libraries_matched": libs, "router_fallback": not cands,
        "catalog": {m["name"]: digest_short(m.get("digest", ""), 90) for m in manifest["modules"]},
    }


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--manifest", default=c.MANIFEST)
    ap.add_argument("--doc", help="document file (use - for stdin)")
    ap.add_argument("--request", default="", help="the user's request text (decides the mode)")
    ap.add_argument("--top", type=int, default=8)
    ap.add_argument("--aliases", default=ALIASES)
    ap.add_argument("--show", metavar="NAME")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--no-catalog", action="store_true")
    a = ap.parse_args(argv)
    m = c.load_manifest(a.manifest)
    if a.show:
        e = next((x for kind, x in c.entries(m) if x["name"] == a.show), None)
        if not e:
            sys.stderr.write(f"error: {a.show} not in manifest\n")
            return c.EXIT_USAGE
        c.emit(e, a.json)
        return c.EXIT_OK
    if not a.doc and not a.request:
        ap.error("--doc or --request is required")
    doc = sys.stdin.read() if a.doc == "-" else (c.read_text(a.doc) if a.doc else "")
    out = route(doc, a.request, m, a.top, load_aliases(a.aliases))
    if a.no_catalog:
        out.pop("catalog")
    c.emit(out, a.json)
    return c.EXIT_OK


if __name__ == "__main__":
    sys.exit(main())
