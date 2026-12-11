#!/usr/bin/env python3
"""Phase 4.5 Adversarial Utility Test (SKILL.md §9; normative text: references/master/utility.md).

Input YAML:
  weights: {w_sovereignty: .., ...}   # or omit and pass --weights objective_vector.yaml
  options: {A: {sovereignty: s, ...}, B: {...}}         # s in [-1, 1]; criterion keys WITHOUT the w_ prefix
  sources:  [{option, criterion, score, module_confidence}]   # optional; confidence-weighted mean per cell
  system_estimate: true      # optional; allows missing cells, which must then be given on the grid {-1,-.5,0,.5,1}
                             # under `estimates: {A: {criterion: s}}`
Generic over criterion keys (6 or 7). Missing score without system_estimate = error.

Output: JSON + Markdown table for memo Section 4.3 + one divergence sentence (fa/en).
Exit: 0 ok, 1 invalid input, 2 usage/IO.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as c  # noqa: E402

GRID = {-1.0, -0.5, 0.0, 0.5, 1.0}


def parse_weights(raw):
    w = {k[2:]: float(v) for k, v in raw.items() if k.startswith("w_") and isinstance(v, (int, float))}
    if not w:
        raise ValueError("no w_* weights found")
    if any(v < 0 for v in w.values()):
        raise ValueError("negative weight")
    tot = sum(w.values())
    renorm = abs(tot - 1) > 0.01
    if renorm:
        w = {k: v / tot for k, v in w.items()}
    return w, renorm


def counter_vector(w, method):
    keys = list(w)
    if method == "complement":
        n = len(keys) - 1
        return {k: (1 - w[k]) / n for k in keys}
    asc = sorted(keys, key=lambda k: (w[k], keys.index(k)))   # smallest weight first, ties by file order
    desc = sorted(w.values(), reverse=True)
    return {k: desc[i] for i, k in enumerate(asc)}


def U(o, w):
    return sum(w[k] * o[k] for k in w)


def build_scores(spec, keys):
    opts = {name: dict(v or {}) for name, v in (spec.get("options") or {}).items()}
    acc = {}
    for s in spec.get("sources") or []:
        acc.setdefault((s["option"], s["criterion"]), []).append((float(s["score"]), float(s["module_confidence"])))
    for (o, k), lst in acc.items():
        tot = sum(cf for _, cf in lst)
        opts.setdefault(o, {})[k] = sum(sc * cf for sc, cf in lst) / tot if tot else sum(sc for sc, _ in lst) / len(lst)
    est = spec.get("estimates") or {}
    estimated = []
    for o in opts:
        for k in keys:
            if k not in opts[o]:
                if spec.get("system_estimate") and k in (est.get(o) or {}):
                    v = float(est[o][k])
                    if v not in GRID:
                        raise ValueError(f"system estimate {o}.{k}={v} not on grid {sorted(GRID)}")
                    opts[o][k] = v
                    estimated.append(f"{o}.{k}")
                else:
                    raise ValueError(f"missing score {o}.{k} (no system_estimate)")
            if not -1 <= float(opts[o][k]) <= 1:
                raise ValueError(f"score {o}.{k} outside [-1, 1]")
    if len(opts) < 2:
        raise ValueError("need at least 2 options")
    return opts, estimated


def rank(opts, w):
    return sorted(opts, key=lambda o: (-U(opts[o], w), list(opts).index(o)))


def run(spec, s):
    uc = s["utility_constants"]
    w, renorm = parse_weights(spec["weights"])
    keys = list(w)
    opts, estimated = build_scores(spec, keys)
    rows_w, top = rank(opts, w), None
    top = rows_w[0]
    spread = max(w.values()) - min(w.values())
    out = {"weights": w, "renormalized": renorm, "system_estimates": estimated}
    if spread < s["uniform_spread_threshold"]:
        d = uc["perturbation_delta"]
        flips = []
        for k in keys:
            p = dict(w)
            p[k] += d
            t = sum(p.values())
            p = {x: v / t for x, v in p.items()}
            new = rank(opts, p)[0]
            flips.append({"criterion": k, "top": new, "utilities": {o: round(U(opts[o], p), 4) for o in opts},
                          "flips": new != top})
        out.update(label="VACUOUS", top=top, perturbation=flips,
                   table=_table(opts, w, None),
                   sentence_en="Counter-vector test is vacuous (near-uniform weights); perturbation: "
                   + (", ".join(f"+{d:.2f} on {f['criterion']} flips {top}→{f['top']}" for f in flips if f["flips"])
                      or "no single +%.2f shift flips the top option" % d) + ".",
                   sentence_fa="آزمون بردار مخالف بی‌معناست (وزن‌ها تقریباً برابرند)؛ آزمون اختلال: "
                   + ("، ".join(f"افزایش {d:.2f} در {f['criterion']} گزینهٔ برتر را از {top} به {f['top']} می‌برد"
                               for f in flips if f["flips"]) or "هیچ اختلال تکی گزینهٔ برتر را عوض نمی‌کند") + ".")
        return out
    wc = counter_vector(w, s["counter_vector_method"])
    rows_c = rank(opts, wc)
    out.update(counter_vector=wc, top=top, top_counter=rows_c[0], table=_table(opts, w, wc))
    if rows_c[0] == top:
        out.update(label="ROBUST", status="CONVERGENT", lambda_star=None,
                   margin_counter=U(opts[top], wc) - U(opts[rows_c[1]], wc),
                   sentence_en=f"Convergent: {top} stays best under the counter-vector.",
                   sentence_fa=f"همگرا: {top} زیر بردار مخالف هم برتر می‌ماند.")
        return out
    best = None
    for j in opts:
        if j == top:
            continue
        a, b = U(opts[top], w) - U(opts[j], w), U(opts[top], wc) - U(opts[j], wc)
        den = a - b
        if den != 0:
            lam = a / den
            if 0 < lam <= 1 and (best is None or lam < best[0]):
                best = (lam, j)
    lam, rival = best
    kstar = max(keys, key=lambda k: abs((wc[k] - w[k]) * (opts[top][k] - opts[rival][k])))
    gap = opts[top][kstar] - opts[rival][kstar]
    label = "ROBUST" if lam >= uc["robust_threshold"] else "MODERATE" if lam >= uc["moderate_threshold"] else "FRAGILE"
    out.update(label=label, status="DIVERGENT", lambda_star=lam, rival=rival, k_star=kstar,
               sentence_en=(f"The recommendation diverges from the counter-vector at [{kstar}: weight "
                            f"{w[kstar]:.2f} → {wc[kstar]:.2f}; score gap s_k({top}) − s_k({rival}) = {gap:.2f}]."),
               sentence_fa=(f"توصیه در معیار [{kstar}: وزن {w[kstar]:.2f} ← {wc[kstar]:.2f}؛ "
                            f"فاصلهٔ نمره {top} و {rival} = {gap:.2f}] از بردار مخالف جدا می‌شود."))
    return out


def _table(opts, w, wc):
    r_w = rank(opts, w)
    hdr = "| option | U(w) | rank |" + (" U(w^c) | rank |" if wc else "")
    sep = "|---|---|---|" + ("---|---|" if wc else "")
    r_c = rank(opts, wc) if wc else None
    lines = [hdr, sep]
    for o in opts:
        ln = f"| {o} | {U(opts[o], w):.4f} | {r_w.index(o) + 1} |"
        if wc:
            ln += f" {U(opts[o], wc):.4f} | {r_c.index(o) + 1} |"
        lines.append(ln)
    return "\n".join(lines)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("input", help="options YAML")
    ap.add_argument("--weights", help="objective_vector.yaml (overrides input.weights)")
    ap.add_argument("--manifest", default=c.MANIFEST)
    ap.add_argument("--markdown", action="store_true", help="print table + sentence only")
    ap.add_argument("--lang", choices=("fa", "en"), default="fa")
    a = ap.parse_args(argv)
    try:
        spec = c.load_yaml(a.input) or {}
        if a.weights:
            spec["weights"] = c.load_yaml(a.weights)
        s = c.settings(c.load_manifest(a.manifest))
    except OSError as e:
        sys.stderr.write(f"error: {e}\n")
        return c.EXIT_USAGE
    try:
        out = run(spec, s)
    except (KeyError, ValueError, TypeError) as e:
        sys.stderr.write(f"error: {e}\n")
        return c.EXIT_FAIL
    if a.markdown:
        lam = f", λ* = {out['lambda_star']:.4f}" if out.get("lambda_star") is not None else ""
        print(out["table"] + f"\n\n**{out['label']}**{lam}. " + out["sentence_" + a.lang])
    else:
        c.emit(out)
    return c.EXIT_OK


if __name__ == "__main__":
    sys.exit(main())
