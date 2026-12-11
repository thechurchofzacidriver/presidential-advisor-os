#!/usr/bin/env python3
"""Module output contract check (SKILL.md §5.1 C1–C8; genealogy G1–G4; invariance §5.2).

  validate_output.py --module NAME --output out.yaml [--envelope env.yaml] [--emit-rejection --attempt N]
  validate_output.py --batch DIR            # every *.yaml in DIR (file stem or `module` key = module name)
  validate_output.py --genealogy prov.yaml  # concept_provenance block(s)
  validate_output.py --module NAME --output A.yaml --invariance-check B.yaml

What stays with the Master (semantic, cannot be machine-checked here):
  * C8 "the module recommends/ranks options but omitted conditional_recommendation" — detecting a
    recommendation in prose is semantic; this script checks the block only when it is present.
  * Whether a statement is causal when `causal_claim` is false (Master may reclassify, §5.4).
  * G2 "attributes motive instead of mechanism" beyond the keyword screen below.

Downgrades (not rejections): causal_claim true without a valid falsifier -> capped + SPECULATIVE.
Warnings: unknown linkage target; C6_WEAK_TRACE; boilerplate priors (batch only, >= 3 modules).
Exit: 0 valid, 1 rejected, 2 usage/IO.
"""
import argparse
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as c  # noqa: E402

BASE_KEYS = {"module", "status", "tags", "confidence", "evidence", "assumptions", "data_gaps",
             "epistemic_priors", "conditional_recommendation", "linkages", "data_requests"}
STATUSES = {"COMPLETE", "PARTIAL", "INSUFFICIENT_EVIDENCE"}
EV_TYPES = {"document", "computed", "benchmark"}
PRIOR_FIELDS = ("concept", "assumed_definition", "source_of_assumption", "falsifiable_by")
BLOCKLIST_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "falsifier_blocklist.yaml")
DIRECTION = re.compile(r"(>|<|≥|≤|=|%|\d|above|below|exceed|fall|rise|increase|decrease|drop|more than|less than|"
                       r"بیش|کمتر|بالای|زیر|افزایش|کاهش|بیشتر|کمتر از|برسد|درصد)", re.I)
MOTIVE = re.compile(r"\b(wants?|intends?|greed|conspir)\w*|می‌خواهد|قصد دارد|توطئه", re.I)


def blocklist():
    try:
        return [c.normalize(x) for x in (c.load_yaml(BLOCKLIST_FILE) or {}).get("phrases", [])]
    except OSError:
        return [c.normalize(x) for x in ("if the policy fails", "if conditions change")]


def _empty(v):
    return v is None or (isinstance(v, (str, list, dict)) and not (v.strip() if isinstance(v, str) else v))


def falsifier_valid(text, bl=None):
    """Observable + measure + direction/threshold. Screen: not blocklisted, >= 4 words, has a direction cue."""
    if _empty(text):
        return False
    n = c.normalize(str(text))
    if any(b and b in n for b in (bl if bl is not None else blocklist())):
        return False
    return len(n.split()) >= 4 and bool(DIRECTION.search(n))


def check(out, name, manifest, envelope=None):
    s = c.settings(manifest)
    entry = next((m for m in manifest["modules"] if m["name"] == name), None)
    fails, warns, downgrades = [], [], []

    def F(code, detail):
        fails.append({"code": code, "detail": detail})

    if entry is None:
        return [{"code": "C1_MALFORMED", "detail": f"module {name!r} not in manifest"}], warns, downgrades
    # C1
    if not isinstance(out, dict):
        return [{"code": "C1_MALFORMED", "detail": "output is not a mapping"}], warns, downgrades
    if "module_output" in out and len(out) == 1:
        out = out["module_output"]
    allowed = BASE_KEYS | set(entry.get("required_fields") or []) | set(entry.get("optional_fields") or []) \
        | set(manifest.get("global_required_fields") or [])
    if out.get("module") != name:
        F("C1_MALFORMED", f"module={out.get('module')!r} != invoked {name!r}")
    extra = set(out) - allowed
    if extra:
        F("C1_MALFORMED", f"unexpected top-level keys {sorted(extra)}")
    if out.get("status") not in STATUSES:
        F("C1_MALFORMED", f"status {out.get('status')!r} not in {sorted(STATUSES)}")
    for key, typ in (("tags", list), ("evidence", list), ("assumptions", list), ("data_gaps", list),
                     ("linkages", list), ("epistemic_priors", list)):
        if key in out and out[key] is not None and not isinstance(out[key], typ):
            F("C1_MALFORMED", f"{key} must be a list")
    tags = out.get("tags") or []
    evidence = out.get("evidence") or []
    # C2
    conf = out.get("confidence")
    if not isinstance(conf, (int, float)) or isinstance(conf, bool) or not 0 <= conf <= 1:
        F("C2_NO_CONFIDENCE", f"confidence {conf!r} missing or outside [0,1]")
    # C3
    insufficient = out.get("status") == "INSUFFICIENT_EVIDENCE"
    if insufficient:
        if _empty(out.get("data_gaps")):
            F("C3_NO_EVIDENCE", "INSUFFICIENT_EVIDENCE requires non-empty data_gaps")
    elif not evidence:
        F("C3_NO_EVIDENCE", "evidence empty while status is not INSUFFICIENT_EVIDENCE")
    for t in tags:
        sup = [e for e in evidence if isinstance(e, dict) and t in (e.get("supports") or [])]
        if not sup:
            F("C3_NO_EVIDENCE", f"tag {t} has no supporting evidence item")
        elif all(e.get("as_of") for e in sup):
            F("C3_NO_EVIDENCE", f"tag {t} supported only by as_of (snapshot) items")
    # C4
    owned = set(entry.get("owned_tags") or [])
    for t in tags:
        if t not in owned:
            F("C4_UNAUTHORIZED_TAG", f"{t} is not in owned_tags of {name}")
    # C5
    for key in list(entry.get("required_fields") or []) + list(manifest.get("global_required_fields") or []):
        if _empty(out.get(key)):
            F("C5_MISSING_REQUIRED_FIELD", f"{key} absent or empty")
    # C6
    for i, e in enumerate(evidence):
        if not isinstance(e, dict):
            F("C1_MALFORMED", f"evidence[{i}] not a mapping")
            continue
        typ = e.get("type")
        if typ not in EV_TYPES:
            F("C1_MALFORMED", f"evidence[{i}].type {typ!r} invalid")
        if _empty(e.get("quote")):
            F("C6_UNTRACEABLE_NUMBER", f"evidence[{i}] has no quote")
        if typ == "computed":
            if _empty(e.get("inputs")):
                if "=" in str(e.get("quote", "")):
                    warns.append({"code": "C6_WEAK_TRACE", "detail": f"evidence[{i}] computed without `inputs`"})
                else:
                    F("C6_UNTRACEABLE_NUMBER", f"evidence[{i}] computed without inputs")
        if typ in ("document", "computed") and e.get("as_of"):
            F("C6_UNTRACEABLE_NUMBER", f"evidence[{i}] type {typ} must not carry as_of")
        if typ == "benchmark" and not e.get("as_of"):
            F("C6_UNTRACEABLE_NUMBER", f"evidence[{i}] benchmark requires as_of")
        if e.get("causal_claim") is True and not falsifier_valid(e.get("falsifier")):
            downgrades.append({"item": f"evidence[{i}]", "cap": s["falsifier_missing_confidence_cap"],
                               "label": "SPECULATIVE"})
    # C7
    pri = out.get("epistemic_priors") or []
    bl = blocklist()
    if len(pri) < s["min_epistemic_priors"]:
        F("C7_EPISTEMIC_PRIORS", f"{len(pri)} priors < min {s['min_epistemic_priors']}")
    for i, p in enumerate(pri):
        if not isinstance(p, dict) or any(_empty(p.get(f)) for f in PRIOR_FIELDS):
            F("C7_EPISTEMIC_PRIORS", f"epistemic_priors[{i}] has an empty field")
        elif any(b in c.normalize(str(p["falsifiable_by"])) for b in bl):
            F("C7_EPISTEMIC_PRIORS", f"epistemic_priors[{i}].falsifiable_by is not an observable")
    # C8
    cr = out.get("conditional_recommendation")
    if cr is not None:
        st = c.normalize(str((cr or {}).get("statement", "")))
        if not re.search(r"target_utility|weights?|وزن|مطلوبیت", st):
            F("C8_UNCONDITIONAL_RECOMMENDATION", "statement not conditioned on target_utility")
        sc = (cr or {}).get("option_scores") or {}
        if len(sc) < 2:
            F("C8_UNCONDITIONAL_RECOMMENDATION", "option_scores needs >= 2 options")
        crit = set(c.CRITERIA) | set(c.OPTIONAL_CRITERIA)
        if envelope and envelope.get("target_utility"):
            crit = {k[2:] for k in envelope["target_utility"] if k.startswith("w_")}
        for o, row in sc.items():
            for k, v in (row or {}).items():
                if k not in crit:
                    F("C1_MALFORMED", f"option_scores.{o}.{k} is not a target_utility criterion")
                if not isinstance(v, (int, float)) or not -1 <= v <= 1:
                    F("C8_UNCONDITIONAL_RECOMMENDATION", f"option_scores.{o}.{k}={v!r} outside [-1,1]")
        if _empty((cr or {}).get("flip_condition")):
            F("C8_UNCONDITIONAL_RECOMMENDATION", "flip_condition empty")
    # warnings
    names = {m["name"] for m in manifest["modules"]} | {"presidential-advisor-os"}
    for l in out.get("linkages") or []:
        if isinstance(l, dict) and l.get("module") not in names:
            warns.append({"code": "UNKNOWN_LINKAGE", "detail": f"{l.get('module')!r} not in manifest (logged as data gap)"})
    return fails, warns, downgrades


def check_genealogy(block):
    items = block if isinstance(block, list) else (block or {}).get("concept_provenance") or block
    items = items if isinstance(items, list) else [items]
    res = []
    for p in items:
        f = []
        p = p or {}
        fields = ("term", "institutional_origin", "historical_context", "beneficiaries_of_current_definition",
                  "alternative_definitions")
        miss = [k for k in fields if _empty(p.get(k))]
        if miss:
            f.append({"code": "G1", "detail": f"missing {miss}"})
        for b in p.get("beneficiaries_of_current_definition") or []:
            if "—" not in str(b) and " - " not in str(b) and ":" not in str(b):
                f.append({"code": "G2", "detail": f"beneficiary without mechanism: {b!r}"})
            elif MOTIVE.search(str(b)):
                f.append({"code": "G2", "detail": f"attributes motive, not mechanism: {b!r}"})
        alts = [c.normalize(str(a)) for a in p.get("alternative_definitions") or []]
        if len(alts) < 1 or len(set(alts)) < len(alts):
            f.append({"code": "G3", "detail": "need >= 1 operationally distinct alternative"})
        for k in ("institutional_origin", "historical_context"):
            v = str(p.get(k, ""))
            if v and v.upper() != "UNKNOWN" and not re.search(r"(source|منبع|document|سند|standard|"
                                                                r"استاندارد|library|analyst-supplied|"
                                                                r"تأییدنشده|\(|\[|§|\d{4})", v, re.I):
                f.append({"code": "G4", "detail": f"{k} stated without a source; cite it, label "
                                                  f"'analyst-supplied, unverified', or UNKNOWN"})
        res.append({"term": p.get("term"), "valid": not f, "failures": f})
    return res


INVARIANT = ("tags", "evidence", "assumptions", "data_gaps", "confidence", "status", "epistemic_priors")


def invariance(a, b):
    a = a.get("module_output", a)
    b = b.get("module_output", b)
    diff = [k for k in INVARIANT if a.get(k) != b.get(k)]
    return [{"code": "C1_MALFORMED", "detail": f"utility leakage: {k} differs between weight vectors"} for k in diff]


def rejection(name, attempt, fails):
    return {"contract_rejection": {
        "module": name, "attempt": attempt,
        "failures": fails,
        "instruction": "Re-emit the full module_output; fix only the listed failures; do not add new findings."}}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--manifest", default=c.MANIFEST)
    ap.add_argument("--module")
    ap.add_argument("--output")
    ap.add_argument("--envelope")
    ap.add_argument("--emit-rejection", action="store_true")
    ap.add_argument("--attempt", type=int, default=1)
    ap.add_argument("--batch")
    ap.add_argument("--genealogy")
    ap.add_argument("--invariance-check")
    a = ap.parse_args(argv)
    try:
        m = c.load_manifest(a.manifest)
        if a.genealogy:
            res = check_genealogy(c.load_yaml(a.genealogy))
            c.emit({"genealogy": res})
            return c.EXIT_OK if all(r["valid"] for r in res) else c.EXIT_FAIL
        if a.batch:
            report, priors = {}, {}
            for fn in sorted(os.listdir(a.batch)):
                if not fn.endswith((".yaml", ".yml")):
                    continue
                o = c.load_yaml(os.path.join(a.batch, fn)) or {}
                o = o.get("module_output", o)
                nm = o.get("module") or os.path.splitext(fn)[0]
                f, w, d = check(o, nm, m)
                report[nm] = {"valid": not f, "failures": f, "warnings": w, "downgrades": d}
                for p in o.get("epistemic_priors") or []:
                    if isinstance(p, dict):
                        key = c.normalize(" ".join(str(p.get(x, "")) for x in PRIOR_FIELDS[1:]))
                        priors.setdefault(key, set()).add(nm)
            boiler = [sorted(v) for v in priors.values() if len(v) >= 3]
            c.emit({"modules": report, "boilerplate_priors": boiler})
            return c.EXIT_OK if all(r["valid"] for r in report.values()) else c.EXIT_FAIL
        if not (a.module and a.output):
            ap.error("--module and --output are required (or use --batch / --genealogy)")
        out = c.load_yaml(a.output)
        env = c.load_yaml(a.envelope) if a.envelope else None
        env = (env or {}).get("invocation", env)
    except OSError as e:
        sys.stderr.write(f"error: {e}\n")
        return c.EXIT_USAGE
    except c.yaml.YAMLError as e:
        out, env = None, None
        fails = [{"code": "C1_MALFORMED", "detail": f"YAML parse error: {e}"}]
        c.emit(rejection(a.module, a.attempt, fails) if a.emit_rejection else {"valid": False, "failures": fails})
        return c.EXIT_FAIL
    fails, warns, downs = check(out, a.module, m, env)
    if a.invariance_check:
        fails += invariance(out or {}, c.load_yaml(a.invariance_check) or {})
    if a.emit_rejection and fails:
        c.emit(rejection(a.module, a.attempt, fails))
    else:
        c.emit({"valid": not fails, "failures": fails, "warnings": warns, "downgrades": downs})
    return c.EXIT_OK if not fails else c.EXIT_FAIL


if __name__ == "__main__":
    sys.exit(main())
