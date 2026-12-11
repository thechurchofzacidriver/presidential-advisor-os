#!/usr/bin/env python3
"""Validate manifest.yaml (SKILL.md §1 "Manifest validation").

Failure codes (all reported together, JSON on stdout):
  M1 parse error                      M2 duplicate entry name (modules+libraries+data_packs)
  M3 missing path / references        M4 duplicate tag (incl. master_owned_tags)
  M5 library/data_pack owns tags      M6 triggers not a non-empty list
  M7 empty digest                     M8 settings / quick_mode type or range error
  M9 MODULE.md frontmatter name != entry name
  M10 module description lacks the INTERNAL MODULE prefix
  M13 empty user_description
  M11 (--strict) entry sha256 != file content hash
  M12 (--strict) manifest.index.yaml stale or missing

Exit: 0 valid, 1 invalid, 2 usage/IO.
"""
import argparse
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as c  # noqa: E402

PREFIX = "INTERNAL MODULE — do not auto-trigger; invoke only via @presidential-advisor-os."
MODES = ("quick", "standard", "full")


def _frontmatter(path):
    try:
        txt = open(path, encoding="utf-8").read()
    except OSError:
        return None
    m = re.match(r"^---\n(.*?)\n---", txt, re.S)
    return c.yaml.safe_load(m.group(1)) if m else None


def _check_settings(s, quick, fail):
    def num(k, lo, hi, integer=False):
        v = s.get(k)
        ok = isinstance(v, (int, float)) and not isinstance(v, bool) and lo <= v <= hi
        if integer:
            ok = ok and float(v).is_integer()
        if not ok:
            fail("M8", f"settings.{k}={v!r} not in [{lo}, {hi}]")

    for k in ("router_confidence_threshold", "falsifier_missing_confidence_cap", "uniform_spread_threshold"):
        num(k, 0, 1)
    for k in ("max_linkage_depth", "max_contract_retries", "min_epistemic_priors", "max_genealogy_terms",
              "max_primary_modules", "max_total_invocations", "quick_max_total_invocations", "min_route_score"):
        num(k, 0, 1000, integer=True)
    if s.get("mode") not in MODES:
        fail("M8", f"settings.mode={s.get('mode')!r} not in {MODES}")
    if s.get("counter_vector_method") not in ("rank_reversal", "complement"):
        fail("M8", "settings.counter_vector_method must be rank_reversal|complement")
    for grp in ("confidence_constants", "utility_constants"):
        for k, v in (s.get(grp) or {}).items():
            if not isinstance(v, (int, float)) or not 0 <= v <= 1:
                fail("M8", f"settings.{grp}.{k}={v!r} not in [0, 1]")
    cc = s.get("confidence_constants", {})
    if cc.get("band_medium", 0) >= cc.get("band_high", 1):
        fail("M8", "band_medium must be < band_high")
    if quick is not None:
        if not isinstance(quick.get("max_primary_modules"), int) or quick["max_primary_modules"] < 1:
            fail("M8", "quick_mode.max_primary_modules must be a positive int")
        for k in ("request_triggers", "full_triggers"):
            if not isinstance(quick.get(k), list) or not quick[k]:
                fail("M8", f"quick_mode.{k} must be a non-empty list")


def validate(path, strict=False, root=None):
    root = root or os.path.dirname(os.path.abspath(path))
    failures = []

    def fail(code, detail):
        failures.append({"code": code, "detail": detail})

    try:
        m = c.load_yaml(path)
        assert isinstance(m, dict) and isinstance(m.get("modules"), list)
    except Exception as e:  # noqa: BLE001
        fail("M1", f"cannot parse manifest: {e}")
        return failures, {}

    names, tag_owner = {}, {}
    for t in m.get("master_owned_tags") or []:
        tag_owner[t] = "<master>"
    for kind, e in c.entries(m):
        n = e.get("name")
        if n in names:
            fail("M2", f"duplicate name {n!r}")
        names[n] = kind
        for key in ("path",) + (("references",) if e.get("references") else ()):
            if not os.path.exists(os.path.join(root, e[key])):
                fail("M3", f"{n}: {key} {e[key]} missing")
        if kind == "module":
            for t in e.get("owned_tags") or []:
                if t in tag_owner:
                    fail("M4", f"tag {t} owned by {tag_owner[t]} and {n}")
                tag_owner[t] = n
            fm = _frontmatter(os.path.join(root, e["path"]))
            if not fm or fm.get("name") != n:
                fail("M9", f"{n}: frontmatter name {fm.get('name') if fm else None!r}")
            if not fm or not str(fm.get("description", "")).startswith(PREFIX):
                fail("M10", f"{n}: description lacks INTERNAL MODULE prefix")
        elif e.get("owned_tags"):
            fail("M5", f"{kind} {n} owns tags")
        if kind != "data_pack":
            if not isinstance(e.get("triggers"), list) or not e["triggers"]:
                fail("M6", f"{n}: triggers must be a non-empty list")
            if not str(e.get("digest", "")).strip():
                fail("M7", f"{n}: empty digest")
            if not str(e.get("user_description", "")).strip():
                fail("M13", f"{n}: empty user_description")
        if strict and kind != "data_pack":
            if e.get("sha256") != c.entry_hash(e, root):
                fail("M11", f"{n}: sha256 stale or missing (run build_manifest.py --write-hashes)")
    _check_settings(c.settings(m), m.get("quick_mode"), fail)
    if strict:
        idx = os.path.join(root, "manifest.index.yaml")
        if not os.path.exists(idx):
            fail("M12", "manifest.index.yaml missing")
        elif (c.load_yaml(idx) or {}).get("generated_from_sha256") != c.sha256_file(path):
            fail("M12", "manifest.index.yaml stale (run build_manifest.py --write-index)")
    stats = {"modules": len(m.get("modules") or []), "libraries": len(m.get("libraries") or []),
             "data_packs": len(m.get("data_packs") or []),
             "module_tags": sum(len(x.get("owned_tags") or []) for x in m["modules"])}
    return failures, stats


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--manifest", default=c.MANIFEST)
    ap.add_argument("--strict", action="store_true", help="also check sha256 hashes (M11) and index freshness (M12)")
    a = ap.parse_args(argv)
    if not os.path.exists(a.manifest):
        sys.stderr.write(f"error: {a.manifest} not found\n")
        return c.EXIT_USAGE
    failures, stats = validate(a.manifest, a.strict)
    c.emit({"valid": not failures, "stats": stats, "failures": failures,
            "status": "OK" if not failures else "MANIFEST_INVALID"})
    return c.EXIT_OK if not failures else c.EXIT_FAIL


if __name__ == "__main__":
    sys.exit(main())
