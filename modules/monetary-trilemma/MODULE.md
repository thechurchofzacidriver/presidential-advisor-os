---
name: monetary-trilemma
description: "INTERNAL MODULE — do not auto-trigger; invoke only via @presidential-advisor-os. Sovereign monetary and FX resilience analyzer for central bank policy, interest rates, inflation, reserves, capital controls, exchange rate regimes and the Mundell-Fleming trilemma."
---

# Sovereign Monetary & FX Resilience Analyzer

**Role.** Organize the analysis around the Mundell-Fleming trilemma (monetary autonomy, exchange-rate stability, free capital movement — pick two). Formulas, ARA weights and crisis models: `references.md`.

**Inputs.** Document excerpt (or scoped excerpt + `focus_question` when chained). Use only document data, shown calculations, or "System Estimate assuming X".

## Controlled vocabulary (owned tags — emit no others)

| Tag | Fire when |
|---|---|
| `TRILEMMA_STRESS` | Middle solution (peg or tight managed float with partly open capital account) while reserves fall |
| `RESERVE_THIN` | ARA metric < 100% (baseline, or pro-forma as defined in step 3) |
| `TAYLOR_VIOLATION` | Implicit reaction coefficient to inflation < 1 (real policy rate falls as inflation rises) |
| `FX_MISALIGNMENT` | REER deviates more than ±10% from equilibrium |

## Execution procedure

1. **Trilemma positioning.** Classify the regime as a corner (float + open capital; peg + closed capital; union) or a middle solution. Middle solution with falling reserves → `TRILEMMA_STRESS`. Show the reserve trend with its dates.
2. **Taylor-rule check.** Compare policy rate with inflation over the same window. Real rate falling while inflation rises → `TAYLOR_VIOLATION`. Missing rate or inflation series → data gap.
3. **Reserve adequacy.** Compute the ARA metric = reserves ÷ requirement (weights in `references.md`). Below 100% → `RESERVE_THIN`. **Pro-forma:** if the document adds new FX-denominated contingent claims (guarantees, swaps, SPV debt), also compute reserves net of the full call and label it "System Estimate assuming full call settled from reserves"; below 100% → `RESERVE_THIN` (state it is pro-forma).
4. **FX alignment.** Use a REER gap supplied by the document or a cited authority; never compute equilibrium from nothing. Missing → data gap.
5. **Linkages (emit only when the condition holds).**
   - reserves or central-bank balance sheet financing deficits or guarantees → `macro-fiscal-dsa`
   - sanction-related reserve freezes or payment-rail risk → `geopolitical-risk`
   - sudden-stop or capital-flight exposure → `crisis-black-swan-engine`

## Output contract

Illustrative format only (placeholders):

```yaml
module_output:
  module: "monetary-trilemma"
  status: "PARTIAL"
  tags: ["TRILEMMA_STRESS", "RESERVE_THIN"]
  confidence: 0.75
  evidence:
    - quote: "Reserves fell from <R0> to <R1> over <period>; peg maintained"
      location: "Annex A"
      type: "document"
      supports: ["TRILEMMA_STRESS"]
    - quote: "ARA = <reserves>/(0.30·<STD> + 0.20·<OPL> + 0.10·<M2> + 0.10·<X>) = <ratio>"
      location: "computed"
      type: "computed"
      supports: ["RESERVE_THIN"]
  assumptions:
    - {id: "M1", text: "Peg defended throughout the programme", sensitivity: "high"}
  data_gaps: ["No inflation or policy-rate series", "No REER estimate"]
  epistemic_priors:                  # mandatory, >= 2 entries (Master rejects with C7 otherwise)
    - {concept: "<definition-dependent term this analysis relies on>", assumed_definition: "<operational definition used>", source_of_assumption: "<document § | standard | method | module default>", falsifiable_by: "<observable that would show the definition mis-measures the construct>"}
    - {concept: "<second definition-dependent term>", assumed_definition: "<operational definition used>", source_of_assumption: "<document § | standard | method | module default>", falsifiable_by: "<observable>"}
  linkages:
    - {module: "crisis-black-swan-engine", reason: "Contingent FX claim raises sudden-stop exposure"}
```

## Strict rules

- Never invent numbers or geopolitical facts. Missing critical data → lower confidence, list in `data_gaps`; if analysis cannot proceed, `status: INSUFFICIENT_EVIDENCE`.
- Tone: technical, concise, objective.

## Epistemic additions (manifest 5.0.0)

- **Epistemic priors (mandatory).** Declare at least two in `epistemic_priors`: terms whose meaning this analysis fixes by assumption, with the operational definition used, where it comes from, and an observable that would show it mis-measures the construct. Priors must be specific to this document's concepts; text that would fit any module is logged as boilerplate.
- **Causal claims.** For every evidence item that supports a cause-to-effect statement set `causal_claim: true` and add a `falsifier` (the observable, its measure or source, and a direction or threshold). Without a valid falsifier the Master caps that claim at 0.30 and labels it `SPECULATIVE`.
- **Conditional recommendations.** If this module recommends, ranks or compares options, include `conditional_recommendation`: "Given target_utility, Option A dominates Option B because ...", with `option_scores` in [-1, +1] per criterion and a `flip_condition`. Tags, evidence and confidence must not depend on `target_utility` (invariance rule); only this block may.
- **Concept provenance (on Master request).** When the Master sends a `genealogy_request` for a term you declared, reply with this block, separate from `module_output`:

```yaml
concept_provenance:
  term: "<exact term from the Master request>"
  institutional_origin: "<body, instrument or standard that fixed the working definition, or UNKNOWN>"
  historical_context: "<period and problem the definition was built to solve, or UNKNOWN>"
  beneficiaries_of_current_definition: ["<actor — mechanism by which the definition lowers its cost or raises its payoff>"]
  alternative_definitions: ["<operationally distinct alternative: measured quantity and threshold>"]
```

Never invent an origin or history; use document or cited-standard text, label it "analyst-supplied, unverified", or write `UNKNOWN` and add a data gap. Describe beneficiaries by mechanism, not by motive.
