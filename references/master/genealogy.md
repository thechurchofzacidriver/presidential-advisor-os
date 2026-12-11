# Phase 2.5 — Concept Genealogy Audit (normative)

Validation G1–G4 is executed by `scripts/validate_output.py --genealogy FILE`. **v6 batching** (`settings.genealogy_batch: true`): send ONE `genealogy_request` per module listing all its selected terms; the module answers with a list of `concept_provenance` blocks. Each request costs one invocation unit (SKILL.md §6 budget).

## Procedure
Run after the contradiction register is closed, before benchmarking.

1. **Select terms.** Take the union of `epistemic_priors[].concept` across all valid module outputs, normalize synonyms, and keep terms that the memo actually uses in Sections 1, 3, 6 or 7 (including any verdict word the Master itself relies on, e.g., "stable", "efficient", "transparent"). Rank by (number of modules declaring the term, use in directives). Audit the top `settings.max_genealogy_terms` (default 8); list the rest in Section 9 as "genealogy not audited".
2. **Request provenance.** For each term send a scoped `genealogy_request` (envelope of §5.2 plus `term`) to every module that declared a prior on it. If two modules assumed different definitions, log a contradiction-register row of type `definition`.
3. **Expected response** (a separate block, not part of `module_output`):

```yaml
concept_provenance:
  term: "<exact term from the request>"
  institutional_origin: "<body, instrument or standard that fixed the working definition, or UNKNOWN>"
  historical_context: "<period and problem the definition was built to solve, or UNKNOWN>"
  beneficiaries_of_current_definition: ["<actor — mechanism by which the definition lowers its cost or raises its payoff>"]
  alternative_definitions: ["<operationally distinct alternative: measured quantity and threshold>"]
```

4. **Validate** (same reject/retry protocol; codes in the log): `G1` any of the five fields missing; `G2` a beneficiary entry without a mechanism, or one that attributes motive or intent instead of a mechanism; `G3` fewer than one alternative definition, or alternatives that measure the same quantity at the same threshold; `G4` origin or history stated as fact without a source in the document, a library, or a cited standard (otherwise it must be labelled "analyst-supplied, unverified", or `UNKNOWN` plus a data gap). Never fabricate an origin. After the final failed retry the row is `PROVENANCE_UNAVAILABLE` and the term is flagged definition-dependent.
5. **Sensitivity check.** For each audited term state whether replacing the working definition by an alternative would change any tag or the ranking of options: `yes / no / untested`. `untested` is allowed; guessing is not.
6. **Output** the Genealogy Table (memo Section 3.5): `term | institutional origin | historical context | beneficiaries (mechanism) | alternative definitions | definition used in this memo | result changes under alternative?`.
