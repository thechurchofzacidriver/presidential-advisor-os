#!/usr/bin/env python3
"""Derive artefacts from manifest.yaml (which stays hand-written and the single source of truth).

  --write-hashes  write `sha256` into each module/library entry
                  (= sha256 of MODULE.md/LIBRARY.md + b"\\n---\\n" + references, in order)
  --write-index   write manifest.index.yaml (<= 8 KB): generated_from_sha256, settings, quick_mode,
                  master_owned_tags, and per entry name / path / digest_short / triggers_top.
                  Run AFTER --write-hashes: hashes change manifest.yaml itself.
  --readme        regenerate the module table between <!-- MODULES:BEGIN --> and <!-- MODULES:END --> in README.md (English digest) and README.fa.md (Persian user_description)
  --check         fail (exit 1) if hashes, index or README table are stale (CI mode)

Order when several are given: hashes, index, readme. Exit 0 ok, 1 stale (--check), 2 usage/IO.
"""
import argparse
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as c  # noqa: E402

INDEX_MAX = 8 * 1024
BEGIN, END = "<!-- MODULES:BEGIN -->", "<!-- MODULES:END -->"


def digest_short(text, limit=160):
    text = " ".join(str(text).split())
    if len(text) <= limit:
        return text
    cut = text[: limit - 1].rsplit(" ", 1)[0]
    return cut + "…"


def hashed_manifest_text(path, root):
    """manifest.yaml text with every module/library `sha256:` line set to the current content hash."""
    m = c.load_yaml(path)
    want = {e["name"]: c.entry_hash(e, root) for kind, e in c.entries(m) if kind != "data_pack"}
    lines, out, cur, in_entry = open(path, encoding="utf-8").read().split("\n"), [], None, False
    for i, ln in enumerate(lines):
        mm = re.match(r"  - name: (\S+)\s*$", ln)
        if mm:
            cur = mm.group(1) if mm.group(1) in want else None
        if cur and re.match(r"    sha256: ", ln):
            continue  # drop old hash; re-inserted after path line
        out.append(ln)
        if cur and re.match(r"    path: ", ln):
            out.append(f'    sha256: "{want[cur]}"')
    return "\n".join(out)


def index_text(path):
    m = c.load_yaml(path)
    s = c.settings(m)
    idx = {
        "generated_from_sha256": c.sha256_file(path),
        "manifest_version": m.get("manifest_version"),
        "settings": s,
        "quick_mode": m.get("quick_mode"),
        "master_owned_tags": m.get("master_owned_tags"),
        "modules": [{"name": e["name"], "d": digest_short(e.get("digest", ""), 80)} for e in m["modules"]],
        "libraries": [{"name": e["name"], "path": e["path"], "d": digest_short(e.get("digest", ""), 110),
                       "triggers_top": e.get("triggers", [])[:6]} for e in m.get("libraries") or []],
    }
    return "# Derived from manifest.yaml by build_manifest.py --write-index. Do not edit.\n" + c.dump_yaml(idx)


def readme_table(path, lang="en"):
    m = c.load_yaml(path)
    if lang == "fa":
        rows = ["| # | ماژول | کاربرد | تگ‌ها |", "|---|---|---|---|"]
        desc, lib = (lambda e: e.get("user_description", "")), "(کتابخانه)"
    else:
        rows = ["| # | Module | What it checks | Tags |", "|---|---|---|---|"]
        desc, lib = (lambda e: digest_short(e.get("digest", ""), 110)), "(library)"
    for i, e in enumerate(m["modules"], 1):
        rows.append(f"| {i} | `{e['name']}` | {desc(e)} | {len(e.get('owned_tags', []))} |")
    for e in m.get("libraries") or []:
        rows.append(f"| — | `{e['name']}` {lib} | {desc(e)} | — |")
    return f"{BEGIN}\n" + "\n".join(rows) + f"\n{END}"


def readme_text(readme, path):
    if not os.path.exists(readme):
        return None
    txt = open(readme, encoding="utf-8").read()
    if BEGIN not in txt or END not in txt:
        return None
    lang = "fa" if readme.endswith(".fa.md") else "en"
    return txt[: txt.index(BEGIN)] + readme_table(path, lang) + txt[txt.index(END) + len(END):]


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--manifest", default=c.MANIFEST)
    ap.add_argument("--write-hashes", action="store_true")
    ap.add_argument("--write-index", action="store_true")
    ap.add_argument("--readme", action="store_true")
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args(argv)
    root = os.path.dirname(os.path.abspath(a.manifest))
    idx_path, readme = os.path.join(root, "manifest.index.yaml"), os.path.join(root, "README.md")
    readme_fa = os.path.join(root, "README.fa.md")
    if not (a.write_hashes or a.write_index or a.readme or a.check):
        ap.print_help()
        return c.EXIT_USAGE
    report = {}
    if a.write_hashes:
        t = hashed_manifest_text(a.manifest, root)  # compute BEFORE opening for write
        open(a.manifest, "w", encoding="utf-8").write(t)
        report["hashes"] = "written"
    if a.write_index:
        t = index_text(a.manifest)
        open(idx_path, "w", encoding="utf-8").write(t)
        report["index_bytes"] = len(t.encode())
        if len(t.encode()) > INDEX_MAX:
            report["index_warning"] = f"index exceeds {INDEX_MAX} bytes"
    if a.readme:
        t = readme_text(readme, a.manifest)
        if t is None:  # noqa: SIM102
            sys.stderr.write(f"error: README lacks {BEGIN} / {END}\n")
            return c.EXIT_USAGE
        open(readme, "w", encoding="utf-8").write(t)
        report["readme"] = "written"
        t = readme_text(readme_fa, a.manifest)
        if t is not None:
            open(readme_fa, "w", encoding="utf-8").write(t)
            report["readme_fa"] = "written"
    if a.check:
        stale = []
        if hashed_manifest_text(a.manifest, root) != open(a.manifest, encoding="utf-8").read():
            stale.append("hashes")
        if not os.path.exists(idx_path) or open(idx_path, encoding="utf-8").read() != index_text(a.manifest):
            stale.append("index")
        elif len(open(idx_path, "rb").read()) > INDEX_MAX:
            stale.append("index_size")
        for rp in (readme, readme_fa):
            rt = readme_text(rp, a.manifest)
            if rt is not None and rt != open(rp, encoding="utf-8").read():
                stale.append(os.path.basename(rp))
        report["stale"] = stale
        c.emit(report)
        return c.EXIT_FAIL if stale else c.EXIT_OK
    c.emit(report)
    return c.EXIT_OK


if __name__ == "__main__":
    sys.exit(main())
