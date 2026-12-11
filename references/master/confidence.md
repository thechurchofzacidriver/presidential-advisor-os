# Confidence aggregation (normative; SKILL.md §8)

Executed by `scripts/confidence.py` (input `run.yaml`; see its `--help`). The constants live in `manifest.yaml` → `settings.confidence_constants` and `settings.falsifier_missing_confidence_cap`; the numbers below are their defaults. They are heuristic calibration defaults, not empirical estimates; change them only in `settings`. v6 adds the hard cap `quick_mode` → max MEDIUM. If the script cannot run, compute by hand from this text and write `UNVERIFIED_BY_SCRIPT: confidence.py` in memo Section 9.

## Procedure

Module confidences are never averaged blindly. Compute the `OVERALL CONFIDENCE` score `C` as follows and print the ledger in the memo header.

1. **Effective module confidence** `c'_i = c_i`, except: `SIMULATED` → `min(c_i, 0.70)`; degraded simulation → `min(c_i, 0.50)`; every tag the module emitted rests only on `SPECULATIVE` claims (§5.4) → `min(c_i, settings.falsifier_missing_confidence_cap)`.
2. **Base** `C0 = Σ(w_i · c'_i) / Σ(w_i)`, with `w_i = 2` for primary modules, `1` for chained. `MODULE_FAILED` modules are excluded from `C0` (penalized below).
3. **Penalties (multiplicative):**

| Factor | Formula |
|---|---|
| Cross-module contradictions | `P_contra = 0.90^U × 0.97^R` (U = unresolved, R = resolved with evidence) |
| Material data gaps | `P_gap = 1 − min(0.30, 0.03 × G)` (G = distinct data gaps across modules after de-duplication) |
| Failed modules | `P_fail = 0.85^F` (F = modules ending `MODULE_FAILED` that the router required) |
| Unresolved linkages (depth cap) | `P_link = 0.97^L` |
| Derived `ASSUMPTION_FRAGILITY` | `P_frag = 0.92^K` (K = distinct fragile-assumption clusters) |

4. `C = clamp(C0 × P_contra × P_gap × P_fail × P_link × P_frag, 0, 1)`.
5. **Bands:** HIGH `C ≥ 0.75`; MEDIUM `0.50 ≤ C < 0.75`; LOW `C < 0.50`.
6. **Hard caps:** a module whose tags drive the Bottom Line returned `INSUFFICIENT_EVIDENCE` → max MEDIUM. Memo labeled `DRAFT_INCOMPLETE` → max MEDIUM. Phase 0 decision `DEFER` → state the band but the verdict is `Defer for Data`. Bottom Line resting only on `SPECULATIVE` claims → max LOW. Phase 4.5 result `FRAGILE` (§9) → max MEDIUM.

The constants are heuristic calibration defaults, not empirical estimates; say so if asked, and change them only in `settings.confidence_constants`. Header format: `0.52 (MEDIUM) — base 0.73 × contradictions 0.90 × gaps 0.85 × fragility 0.92`.


7. **v6 hard cap:** mode `quick` → max MEDIUM (reason `quick_mode`).
