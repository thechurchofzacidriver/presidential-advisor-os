#!/usr/bin/env python3
"""OVERALL CONFIDENCE aggregation (SKILL.md §8; normative text: references/master/confidence.md).

Input run.yaml:
  modules: [{name, role: primary|chained, status: COMPLETE|PARTIAL|INSUFFICIENT_EVIDENCE|MODULE_FAILED,
             execution: normal|simulated|degraded, confidence: <float>, speculative_only: <bool>}]
  contradictions: {unresolved: U, resolved: R}
  data_gaps: ["..."]            # de-duplicated after normalisation (common.dedup_gaps)
  failed_required: F            # optional; default = MODULE_FAILED modules in the list
  unresolved_linkages: L
  fragile_clusters: K
  hard_caps: [{reason: <see CAP_REASONS>, max_band: HIGH|MEDIUM|LOW}]

Output (JSON): every intermediate value + `ledger`, e.g.
  0.42 (LOW) — base 0.72 × contradictions 0.87 × gaps 0.88 × failed 0.85 × links 0.97 × fragility 0.92
Factors equal to 1.00 are omitted; caps are appended as "— caps: MEDIUM (reason)".
The band is computed from the UNROUNDED score, then capped. Display uses .2f.
Exit: 0 ok, 1 invalid input, 2 usage/IO.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as c  # noqa: E402

BANDS = ["LOW", "MEDIUM", "HIGH"]
CAP_REASONS = {
    "bottom_line_insufficient": "MEDIUM", "draft_incomplete": "MEDIUM", "defer": None,
    "speculative_only_bottom_line": "LOW", "phase45_fragile": "MEDIUM", "quick_mode": "MEDIUM",
}


def band_of(x, k):
    return "HIGH" if x >= k["band_high"] else "MEDIUM" if x >= k["band_medium"] else "LOW"


def compute(run, s):
    k = s["confidence_constants"]
    spec_cap = s["falsifier_missing_confidence_cap"]
    num = den = 0.0
    eff, failed = [], 0
    for m in run.get("modules") or []:
        if m.get("status") == "MODULE_FAILED":
            failed += 1
            eff.append({"name": m.get("name"), "excluded": "MODULE_FAILED"})
            continue
        ci = float(m["confidence"])
        if not 0 <= ci <= 1:
            raise ValueError(f"{m.get('name')}: confidence {ci} outside [0,1]")
        ex = m.get("execution", "normal")
        if ex == "simulated":
            ci = min(ci, k["simulated_cap"])
        elif ex == "degraded":
            ci = min(ci, k["degraded_cap"])
        if m.get("speculative_only"):
            ci = min(ci, spec_cap)
        w = 2 if m.get("role", "primary") == "primary" else 1
        num += w * ci
        den += w
        eff.append({"name": m.get("name"), "weight": w, "effective": ci})
    if den == 0:
        raise ValueError("no non-failed module to aggregate")
    c0 = num / den
    con = run.get("contradictions") or {}
    U, R = int(con.get("unresolved", 0)), int(con.get("resolved", 0))
    G = len(c.dedup_gaps(run.get("data_gaps")))
    F = int(run.get("failed_required", failed))
    L, K = int(run.get("unresolved_linkages", 0)), int(run.get("fragile_clusters", 0))
    f = {
        "contradictions": k["contra_unresolved"] ** U * k["contra_resolved"] ** R,
        "gaps": 1 - min(k["gap_cap"], k["gap_per_item"] * G),
        "failed": k["fail_factor"] ** F,
        "links": k["link_factor"] ** L,
        "fragility": k["frag_factor"] ** K,
    }
    score = c0
    for v in f.values():
        score *= v
    score = max(0.0, min(1.0, score))
    raw_band = band_of(score, k)
    band, caps, defer = raw_band, [], False
    for cap in run.get("hard_caps") or []:
        reason = cap.get("reason")
        if reason not in CAP_REASONS:
            raise ValueError(f"unknown hard_cap reason {reason!r}")
        if reason == "defer":
            defer = True
            caps.append({"reason": reason, "max_band": None})
            continue
        mx = cap.get("max_band") or CAP_REASONS[reason]
        caps.append({"reason": reason, "max_band": mx})
        if BANDS.index(band) > BANDS.index(mx):
            band = mx
    parts = [f"base {c0:.2f}"] + [f"{n} {v:.2f}" for n, v in f.items() if round(v, 2) != 1.00]
    ledger = f"{score:.2f} ({band}) — " + " × ".join(parts)
    applied = [x for x in caps if x["max_band"]]
    if applied:
        ledger += " — caps: " + ", ".join(f"{x['max_band']} ({x['reason']})" for x in applied)
    if defer:
        ledger += " — verdict: Defer for Data"
    return {"C0": c0, "factors": f, "counts": {"U": U, "R": R, "G": G, "F": F, "L": L, "K": K},
            "C": score, "band_uncapped": raw_band, "band": band, "caps": caps, "effective": eff,
            "ledger": ledger}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("run", help="run.yaml")
    ap.add_argument("--manifest", default=c.MANIFEST)
    ap.add_argument("--ledger-only", action="store_true")
    a = ap.parse_args(argv)
    try:
        run = c.load_yaml(a.run)
        s = c.settings(c.load_manifest(a.manifest))
    except OSError as e:
        sys.stderr.write(f"error: {e}\n")
        return c.EXIT_USAGE
    try:
        out = compute(run or {}, s)
    except (KeyError, ValueError, TypeError) as e:
        sys.stderr.write(f"error: invalid run.yaml: {e}\n")
        return c.EXIT_FAIL
    if a.ledger_only:
        print(out["ledger"])
    else:
        c.emit(out)
    return c.EXIT_OK


if __name__ == "__main__":
    sys.exit(main())
