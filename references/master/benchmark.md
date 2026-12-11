# Phase 3 — Global Benchmarking (normative)

Library cases come from manifest `libraries`; dated figures from `data_packs` (`scripts/data_pack.py get`). Both are E2 benchmark items: they corroborate and never alone support a tag (C3).

## Procedure
A benchmark case may be used only if it is supplied by the document or the user, comes from a registered library (manifest `libraries`) whose trigger matched, or is clearly flagged "analyst-supplied, unverified". Never invent precedents. **Library cases:** load the library's `LIBRARY.md`, take its `library_output` rows, and apply its verification gating (`confirmed` may be cited with `as_of`; `reported` only as "reported, unconfirmed"; `needs-confirmation` only as a hypothesis listed in information requests). Library cases are benchmark items: they corroborate and never alone support a tag. A library that lists only successes can score criterion 5 at best `partial`; record that. Score each candidate on five criteria — `match / partial / mismatch`:
1. **Institutional capacity** (bureaucratic quality, enforcement, procurement integrity)
2. **Structural similarity** (income level, size, openness, factor endowments)
3. **Policy-regime similarity** (exchange regime, capital account, fiscal rules)
4. **Period comparability** (global conditions, technology cycle, financing environment)
5. **Survivorship check** (failures with the same policy are considered, not only successes)

Apply the benchmark only if criterion 1 is not `mismatch` and ≥3 of 5 are `match`. Otherwise do not transplant it; emit master-derived `ASSUMPTION_FRAGILITY`. Output a table `case | c1…c5 | decision`.
