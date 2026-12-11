# Quality Gate (normative; SKILL.md §9 Phase 6)

Executed by `scripts/quality_gate.py --memo memo.md --run run.yaml --manual manual_checks.yaml [--outputs-dir DIR]`.

**Item kinds.** AUTO (script decides): QG3, QG4, QG7, QG8, QG12, QG13, QG14, QG16, QG21, QG23. PARTIAL (script checks structure and counts; the Master owns meaning): QG5, QG6, QG9, QG10, QG11, QG15, QG17, QG19, QG20. MANUAL (the Master writes `pass`/`fail` per item in `manual_checks.yaml`): QG1, QG2, QG18, QG22. A MANUAL item with no entry is `UNKNOWN` and counts as failed.

**Critical (full/standard):** QG1, QG2, QG13, QG18, QG20, QG22. More than 2 failures or any failed critical item → `DRAFT_INCOMPLETE`.

**Quick Gate** (mode `quick`, 12 items): QG1, QG2, QG4, QG5, QG8, QG12, QG13, QG14, QG18, QG21, QG22 + `QQ1` (CHECKLIST has exactly 5 items, each `action — agency — deadline`, each traceable to a tag or data gap). Critical: QG1, QG2, QG13, QG18, QG22. Header: `**QUALITY GATE:** QUICK PASSED n/12`.

**QG21 code rule (v6).** In Sections 0–1, a code is forbidden outside backticks only if it is a manifest tag or contains `_` (so plain acronyms like OECD and band words are allowed).

## Full checklist (23 items)

| # | Check | Critical |
|---|---|---|
| QG1 | Every figure traceable (document / shown calculation / labeled System Estimate) | ✔ |
| QG2 | Dissent section has steel-man and rebuttal | ✔ |
| QG3 | Sections 0–10 all present, including 3.5 and 4.3 | |
| QG4 | Every tag in memo is manifest-owned or master-derived, with evidence and confidence | |
| QG5 | All routed modules contract-valid or recorded as `MODULE_FAILED`; rejections logged | |
| QG6 | Contradiction register complete; each row has a resolution status | |
| QG7 | Linkage depth ≤ 2, no loops, unresolved linkages listed | |
| QG8 | Triage Record present and DEFER rule evaluated | |
| QG9 | Three framings, each with a falsifier | |
| QG10 | Red Team ≥3 actors; Pre-Mortem ≥3 causes with tripwires | |
| QG11 | Incidence grid covers required groups; no guessed cells | |
| QG12 | Every directive has agency, deadline and a supporting tag | |
| QG13 | Required System Flags reproduced verbatim when legal/geopolitical modules ran | ✔ |
| QG14 | Confidence ledger printed and arithmetic re-checked | |
| QG15 | Verdict addresses every flag with confidence ≥ 0.70 | |
| QG16 | `objective_vector.yaml` read, validated and injected into every module invocation; header states its source | |
| QG17 | Every routed module output has ≥ `min_epistemic_priors` valid `epistemic_priors` (or is `MODULE_FAILED`); boilerplate priors logged | |
| QG18 | Every causal claim has a valid falsifier or is labelled `SPECULATIVE` with confidence ≤ 0.30; Bottom Line is not sole-sourced from `SPECULATIVE` claims | ✔ |
| QG19 | Genealogy Table present for all selected terms; unaudited terms listed | |
| QG20 | Phase 4.5 executed; Divergence Point (or `CONVERGENT`/`VACUOUS`) stated; invariance check passed | ✔ |
| QG21 | Section 0 present; no tag code, formula or untranslated jargon in Sections 0–1; every term of art is in the Glossary (Section 10); Sections 2–9 have a lead line | |
| QG22 | Plain restatements add no claim, number or certainty beyond Sections 1–9 (spot-check every Section 0 line against its source) | ✔ |
| QG23 | Section 9 logs which scripts ran (`route.py`, `validate_output.py`, `confidence.py`, `utility_test.py`, `quality_gate.py`) or `UNVERIFIED_BY_SCRIPT: <script>` for each check done by hand | |

**More than 2 failures, or any failed critical item → label the memo `DRAFT_INCOMPLETE`.**
