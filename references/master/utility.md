# Phase 4.5 — Adversarial Utility Test (normative)

Executed by `scripts/utility_test.py` (generic over criterion keys; 6 or 7 criteria). Thresholds and the perturbation step live in `settings.utility_constants` (defaults: robust 0.50, moderate 0.20, delta 0.10) and `settings.counter_vector_method` / `uniform_spread_threshold`. Verified fixtures: `tests/unit/test_utility.py` (F1 ROBUST λ*=0.94; F2 FRAGILE λ*=0.13636; F3 VACUOUS).

## Procedure
Run after Phase 4. Purpose: show how much of the recommendation is carried by the weights rather than by the evidence. It re-scores options; it never re-opens findings.

1. **Counter-vector `w^c`.** Method `settings.counter_vector_method`:
   - `rank_reversal` (default): sort the six weights descending and assign the i-th largest value to the criterion that holds the i-th smallest weight (ties broken by the key order of the file). The multiset of weights is preserved, so the counter-actor has the same total stakes pointed the opposite way.
   - `complement`: `w^c_k = (1 - w_k) / 5` (always on the simplex; weaker, because it compresses toward uniform).
   - If `max(w) - min(w) < settings.uniform_spread_threshold` the test is `VACUOUS`: replace it by a perturbation test (raise each `w_k` by 0.10, renormalize, re-rank) and report which perturbation flips the top option.
2. **Scores.** Take `option_scores` from module `conditional_recommendation` blocks (confidence-weighted mean when several modules score the same option and criterion). A missing score is a System Estimate on the ordinal grid {-1, -0.5, 0, 0.5, 1} and is labelled as such.
3. **Compute** `U(o; w)` and `U(o; w^c)` for every Section 6 option (Status Quo included); rank both. `o*` = best under `w`, `o^c` = best under `w^c`.
4. **Divergence.** If `o* = o^c`: `CONVERGENT`, report the utility margin under `w^c`. Otherwise define the path `w(λ) = (1-λ)w + λ w^c`, λ in [0,1]. Utilities are linear in λ, so the first rank change is exact: for each rival `j`, `λ_j = (U_{o*}(w) - U_j(w)) / ((U_{o*}(w) - U_j(w)) - (U_{o*}(w^c) - U_j(w^c)))` when the denominator is non-zero and `λ_j` is in (0, 1]; `λ* = min_j λ_j` with its rival `o'`. The **divergence criterion** is `k* = argmax_k | (w^c_k - w_k) · (s_k(o*) - s_k(o')) |`.
5. **Robustness label** (heuristic, change only here): `ROBUST` if `CONVERGENT` or `λ* ≥ 0.50`; `MODERATE` if `0.20 ≤ λ* < 0.50`; `FRAGILE` if `λ* < 0.20`.
6. **Counter-actor reading** (three lines): premises the counter-actor accepts unchanged (all w-invariant findings and tags); premises it would redefine (the `epistemic_priors` whose concept maps to a criterion definition or to a Genealogy Table row); the single observation that would move it.
7. **Invariance check.** Tags, evidence and confidence must be identical before and after the counter run. Any difference is a procedural error to fix, not a finding.
8. **Output** (memo Section 4.3): table `option | U(w) | rank | U(w^c) | rank`, the label and `λ*`, and exactly one sentence: "The recommendation diverges from the counter-vector at [criterion k*: weight a → b; score gap s_k(o*) − s_k(o') = g]." For `CONVERGENT` or `VACUOUS` say so instead. A `FRAGILE` label must appear in the Bottom Line.

## Conditional recommendations and dominance (SKILL.md §5.3)

Let `s_k(o) in [-1, +1]` be a module's score of option `o` on criterion `k` (the weight key `w_k` maps to criterion `k`, e.g. `w_growth` to `growth`), and `U(o; w) = sum_k w_k * s_k(o)`. "Option A dominates Option B given target_utility" means `U(A; w) > U(B; w)` (weighted dominance). Report **Pareto dominance** separately (`s_k(A) >= s_k(B)` for all k, strict for at least one); weighted dominance without Pareto dominance means the ranking depends on the weights, and the module must state in `flip_condition` which weight change reverses it. Criteria are scored against `operational_definitions` in `objective_vector.yaml`; a module that scores `geopolitical_alignment` without the `alignment_reference` set must record that as a data gap and score 0.
