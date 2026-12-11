#!/usr/bin/env python3
"""Quality Gate (SKILL.md §9 Phase 6; normative list: references/master/quality_gate.md).

  quality_gate.py --memo memo.md [--run run.yaml] [--manual manual_checks.yaml] [--outputs-dir DIR]
                  [--mode quick|standard|full] [--manifest manifest.yaml]

Full/standard: 23 items (QG1–QG23). Quick: 12 items (QG1, 2, 4, 5, 8, 12, 13, 14, 18, 21, 22 + QQ1).
Item kinds:  AUTO (checked here) · PARTIAL (structure/count only; meaning stays with the Master) ·
             MANUAL (QG1, QG2, QG18, QG22: the Master records pass/fail in manual_checks.yaml).
A MANUAL item without a manual entry, or an AUTO/PARTIAL item whose input (run.yaml, outputs) is missing,
is UNKNOWN. UNKNOWN on a MANUAL or critical item counts as a failure.
DRAFT_INCOMPLETE when > 2 failures or any critical failure.
Mode is read from the memo header (**MODE:** / **حالت:**) unless --mode is given.
Exit: 0 passed, 1 DRAFT_INCOMPLETE, 2 usage/IO.
"""
import argparse
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as c  # noqa: E402
import confidence  # noqa: E402

FA_DIGITS = str.maketrans("۰۱۲۳۴۵۶۷۸۹٫", "0123456789.")
CRITICAL_FULL = {"QG1", "QG2", "QG13", "QG18", "QG20", "QG22"}
CRITICAL_QUICK = {"QG1", "QG2", "QG13", "QG18", "QG22"}
QUICK_ITEMS = ["QG1", "QG2", "QG4", "QG5", "QG8", "QG12", "QG13", "QG14", "QG18", "QG21", "QG22", "QQ1"]
MANUAL = {"QG1", "QG2", "QG18", "QG22"}
FULL_SECTIONS = ["0", "1", "2", "3", "3.5", "4", "4.1", "4.2", "4.3", "5", "6", "7", "8", "9", "10"]
QUICK_SECTIONS = ["0", "1", "3", "7", "8", "9", "10"]
LABELS = {
    "mode": ("MODE", "حالت"),
    "confidence": ("OVERALL CONFIDENCE", "اطمینان کل"),
    "utility": ("TARGET UTILITY", "بردار مطلوبیت"),
}
NON_TAG_CODES = {"SPECULATIVE", "SIMULATED", "DRAFT_INCOMPLETE", "MODULE_FAILED", "QUICK_SCAN", "ROUTER_FALLBACK",
                 "UNVERIFIED_BY_SCRIPT", "MANIFEST_INVALID", "PROVENANCE_UNAVAILABLE", "DEFAULT_UNIFORM",
                 "USER_INLINE", "CONVERGENT", "VACUOUS", "ROBUST", "MODERATE", "FRAGILE", "COMPLETE", "PARTIAL",
                 "INDEX_STALE", "SYSTEM_FLAG"}
PLAIN_LEAD = re.compile(r"^\*(به زبان ساده|in plain words)[:：]", re.I)
CODE = re.compile(r"\b[A-Z][A-Z0-9]*_[A-Z0-9_]+\b")


def num(s):
    m = re.search(r"\d+(?:\.\d+)?", s.translate(FA_DIGITS))
    return float(m.group(0)) if m else None


def parse(md):
    """-> header dict (label -> value), sections dict (number -> text), order list."""
    header, sections, order, cur = {}, {}, [], None
    for ln in md.splitlines():
        h = re.match(r"^(#{2,3})\s+([0-9۰-۹]+(?:[.٫][0-9۰-۹]+)?)[.)]?\s", ln)
        if h:
            cur = h.group(2).translate(FA_DIGITS)
            sections[cur] = ""
            order.append(cur)
            continue
        if re.match(r"^##\s+(CHECKLIST|چک‌?لیست)", ln, re.I):
            cur = "CHECKLIST"
            sections[cur] = ""
            order.append(cur)
            continue
        if cur is None:
            hm = re.match(r"^\*\*(.+?):\*\*\s*(.*)$", ln.strip())
            if hm:
                header[hm.group(1).strip()] = hm.group(2).strip()
        else:
            sections[cur] += ln + "\n"
    return header, sections, order


def hget(header, key):
    for lab in LABELS[key]:
        for k, v in header.items():
            if k.upper() == lab or k == lab:
                return v
    return None


def table_rows(text):
    rows = [[x.strip() for x in l.strip().strip("|").split("|")] for l in text.splitlines() if l.strip().startswith("|")]
    return [r for r in rows[1:] if not all(set(x) <= set("-: ") for x in r)]


def strip_code(text):
    return re.sub(r"`[^`]*`", "", text)


def gate(md, manifest, run=None, manual=None, outputs=None, mode=None):
    header, sec, order = parse(md)
    hm = hget(header, "mode") or ""
    mode = mode or ("quick" if re.search(r"QUICK|سریع", hm, re.I) else
                    "standard" if re.search(r"STANDARD|استاندارد", hm, re.I) else "full")
    quick = mode == "quick"
    tags = {t for m in manifest["modules"] for t in m["owned_tags"]} | set(manifest["master_owned_tags"])
    res = {}

    def R(item, status, detail=""):
        res[item] = {"status": status, "detail": detail}

    manual = manual or {}
    for q in MANUAL:
        v = str(manual.get(q, "")).lower()
        R(q, "PASS" if v == "pass" else "FAIL" if v == "fail" else "UNKNOWN", "manual")
    if "8" not in sec or len(re.findall(r"^>", sec.get("8", ""), re.M)) < 2:
        R("QG2", "FAIL", "Section 8 missing or lacks steel-man + rebuttal quotes")
    # QG3 sections
    need = QUICK_SECTIONS if quick else FULL_SECTIONS
    missing = [s for s in need if s not in sec]
    if quick and "CHECKLIST" not in sec:
        missing.append("CHECKLIST")
    R("QG3", "FAIL" if missing else "PASS", f"missing {missing}" if missing else "")
    # QG4 tags in Section 3 table
    bad = []
    for r in table_rows(sec.get("3", "").split("*Contradiction")[0]):
        for t in CODE.findall(r[0] if r else ""):
            if t not in tags and t not in NON_TAG_CODES:
                bad.append(t)
    R("QG4", "FAIL" if bad else "PASS", f"unknown tags {sorted(set(bad))}" if bad else "")
    # QG5 module statuses (run)
    if run and run.get("modules") is not None:
        ok = all(m.get("status") in ("COMPLETE", "PARTIAL", "INSUFFICIENT_EVIDENCE", "MODULE_FAILED")
                 for m in run["modules"])
        R("QG5", "PASS" if ok else "FAIL", "run.yaml statuses")
    else:
        R("QG5", "UNKNOWN", "no run.yaml")
    # QG6 contradiction register
    s3 = sec.get("3", "")
    if re.search(r"contradiction|تناقض", s3, re.I):
        reg = s3[re.search(r"contradiction|تناقض", s3, re.I).start():]
        rows = table_rows(reg)
        okr = all(re.search(r"RESOLVED|UNRESOLVED|ESCALATED|حل‌?شده|حل‌?نشده|ارجاع", " ".join(r), re.I) for r in rows)
        R("QG6", "PASS" if okr else "FAIL", f"{len(rows)} rows")
    else:
        R("QG6", "FAIL", "no contradiction register")
    # QG7 routing log
    R("QG7", "PASS" if re.search(r"routing|مسیریابی", sec.get("9", ""), re.I) else "FAIL", "Section 9 routing log")
    # QG8 triage
    tr = (run or {}).get("triage_record")
    if tr:
        di, rev, dec = (tr.get("data_integrity") or {}).get("score"), tr.get("reversibility"), tr.get("triage_decision")
        must_defer = di is not None and di <= 2 and rev == "IRREVERSIBLE"
        R("QG8", "FAIL" if must_defer and dec != "DEFER" else "PASS", f"integrity={di} reversibility={rev} decision={dec}")
    else:
        R("QG8", "PASS" if re.search(r"triage|تریاژ", md, re.I) else "UNKNOWN", "memo text only")
    # QG9 framings
    R("QG9", "PASS" if len(table_rows(sec.get("2", ""))) >= 3 else "FAIL", "3 framings")
    # QG10 red team / pre-mortem
    rt, pm = len(table_rows(sec.get("4.1", ""))), len(table_rows(sec.get("4.2", "")))
    R("QG10", "PASS" if rt >= 3 and pm >= 3 else "FAIL", f"red team {rt}, pre-mortem {pm}")
    # QG11 incidence grid
    s5 = sec.get("5", "").translate(FA_DIGITS)
    groups = all(re.search(p, s5) for p in (r"1\s*[–-]\s*3", r"4\s*[–-]\s*7", r"8\s*[–-]\s*10"))
    R("QG11", "PASS" if groups and len(table_rows(s5)) >= 5 else "FAIL", "deciles 1–3/4–7/8–10 + ≥2 regions")
    # QG12 directives complete
    drows = table_rows(sec.get("7", ""))
    incomplete = [r for r in drows if len(r) < 5 or any(not x or "{{" in x for x in r[1:5])]
    R("QG12", "PASS" if drows and not incomplete else "FAIL", f"{len(drows)} rows, {len(incomplete)} incomplete")
    # QG13 system flags verbatim
    if outputs:
        flags = [str(o.get("system_flag")) for o in outputs if o.get("system_flag")]
        miss = [f[:40] for f in flags if " ".join(f.split()) not in " ".join(md.split())]
        R("QG13", "FAIL" if miss else "PASS", f"missing verbatim: {miss}" if miss else f"{len(flags)} flags")
    else:
        need_flag = any(m.get("name") in ("legal-constitutional-engine", "geopolitical-risk", "policy-space-auditor")
                        for m in (run or {}).get("modules") or [])
        has = re.search(r"SYSTEM FLAG", md)
        if need_flag and not has:
            R("QG13", "FAIL", "required SYSTEM FLAG absent")
        else:
            R("QG13", "PASS" if (run or has) else "UNKNOWN", "presence only (no --outputs-dir)")
    # QG14 ledger
    cv = hget(header, "confidence")
    if not cv:
        R("QG14", "FAIL", "confidence header missing")
    elif run and run.get("modules"):
        got = num(cv)
        calc = confidence.compute(run, c.settings(manifest))
        okc = got is not None and abs(got - calc["C"]) <= 0.01 and calc["band"] in cv.upper().replace("بالا", "HIGH").replace("متوسط", "MEDIUM").replace("پایین", "LOW")
        R("QG14", "PASS" if okc else "FAIL", f"memo {got} vs computed {calc['C']:.4f} {calc['band']}")
    else:
        R("QG14", "UNKNOWN", "no run.yaml to recompute")
    # QG15 high-confidence flags addressed
    hi = []
    for r in table_rows(s3.split("*Contradiction")[0]):
        conf_cells = [num(x) for x in r[1:] if num(x) is not None and num(x) <= 1]
        if conf_cells and max(conf_cells) >= 0.70:
            hi += CODE.findall(r[0])
    body = sec.get("1", "") + sec.get("6", "") + sec.get("7", "") + sec.get("0", "")
    un = [t for t in hi if t not in body and t not in NON_TAG_CODES]
    R("QG15", "PASS" if not un else "FAIL", f"not addressed: {un}" if un else "")
    # QG16 target utility
    R("QG16", "PASS" if hget(header, "utility") else "FAIL", "TARGET UTILITY header")
    # QG17 priors (run)
    if run and run.get("modules") and all("priors" in m or m.get("status") == "MODULE_FAILED" for m in run["modules"]):
        mn = c.settings(manifest)["min_epistemic_priors"]
        bad17 = [m["name"] for m in run["modules"] if m.get("status") != "MODULE_FAILED" and m["priors"] < mn]
        R("QG17", "FAIL" if bad17 else "PASS", f"below min: {bad17}" if bad17 else "")
    else:
        R("QG17", "UNKNOWN", "run.yaml lacks per-module `priors` counts")
    # QG19 genealogy
    R("QG19", "PASS" if table_rows(sec.get("3.5", "")) else "FAIL", "genealogy table rows")
    # QG20 phase 4.5
    s43 = sec.get("4.3", "")
    lab = re.search(r"ROBUST|MODERATE|FRAGILE|CONVERGENT|VACUOUS|شکننده|پایدار|بی‌معنا", s43)
    frag_ok = not re.search(r"FRAGILE|شکننده", s43) or re.search(r"FRAGILE|شکننده", sec.get("1", "") + sec.get("0", ""))
    R("QG20", "PASS" if lab and frag_ok else "FAIL", "label present; FRAGILE echoed in Bottom Line")
    # QG21 plain language
    raw = [t for s in ("0", "1") for t in CODE.findall(strip_code(sec.get(s, ""))) if t in tags or "_" in t]
    leads = [s for s in (QUICK_SECTIONS if quick else ["2", "3", "4", "5", "6", "7", "8", "9"])
             if s not in ("0", "1", "10") and s in sec and not PLAIN_LEAD.match(sec[s].strip())
             and not (s == "4" and not sec[s].strip() and PLAIN_LEAD.match(sec.get("4.1", "").strip()))]
    gloss = len(table_rows(sec.get("10", "")))
    ok21 = "0" in sec and not raw and not leads and gloss >= 1
    R("QG21", "PASS" if ok21 else "FAIL", f"raw codes {sorted(set(raw))}; no lead line {leads}; glossary rows {gloss}")
    # QG23 scripts logged
    R("QG23", "PASS" if re.search(r"(route|validate_output|confidence|utility_test|quality_gate)\.py|"
                                  r"UNVERIFIED_BY_SCRIPT", sec.get("9", "")) else "FAIL", "Section 9 script log")
    # QQ1 quick checklist
    items = [l for l in sec.get("CHECKLIST", "").splitlines() if re.match(r"^\s*[-*]\s*(\[.\]\s*)?\S", l)]
    R("QQ1", "PASS" if len(items) == 5 and all("—" in l or " - " in l for l in items) else "FAIL",
      f"{len(items)} items")
    # assemble
    wanted = QUICK_ITEMS if quick else [f"QG{i}" for i in range(1, 24)]
    crit = CRITICAL_QUICK if quick else CRITICAL_FULL
    items = {k: res[k] for k in wanted}
    failed = [k for k, v in items.items() if v["status"] == "FAIL"
              or (v["status"] == "UNKNOWN" and (k in MANUAL or k in crit))]
    unknown = [k for k, v in items.items() if v["status"] == "UNKNOWN"]
    crit_failed = [k for k in failed if k in crit]
    passed = sum(1 for v in items.values() if v["status"] == "PASS")
    draft = len(failed) > 2 or bool(crit_failed)
    label = (f"QUICK PASSED {passed}/{len(wanted)}" if quick else f"PASSED {passed}/{len(wanted)}")
    return {"mode": mode, "passed": passed, "total": len(wanted), "failed": failed, "unknown": unknown,
            "critical_failed": crit_failed, "draft_incomplete": draft,
            "header_line": "DRAFT_INCOMPLETE — failed " + ", ".join(failed) if draft else label, "items": items}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--memo", required=True)
    ap.add_argument("--manifest", default=c.MANIFEST)
    ap.add_argument("--run")
    ap.add_argument("--manual")
    ap.add_argument("--outputs-dir")
    ap.add_argument("--mode", choices=("quick", "standard", "full"))
    a = ap.parse_args(argv)
    try:
        md = c.read_text(a.memo)
        m = c.load_manifest(a.manifest)
        run = c.load_yaml(a.run) if a.run else None
        manual = c.load_yaml(a.manual) if a.manual else None
        outs = None
        if a.outputs_dir:
            outs = [(c.load_yaml(os.path.join(a.outputs_dir, f)) or {}) for f in sorted(os.listdir(a.outputs_dir))
                    if f.endswith((".yaml", ".yml"))]
            outs = [o.get("module_output", o) for o in outs]
    except OSError as e:
        sys.stderr.write(f"error: {e}\n")
        return c.EXIT_USAGE
    out = gate(md, m, run, manual, outs, a.mode)
    c.emit(out)
    return c.EXIT_FAIL if out["draft_incomplete"] else c.EXIT_OK


if __name__ == "__main__":
    sys.exit(main())
