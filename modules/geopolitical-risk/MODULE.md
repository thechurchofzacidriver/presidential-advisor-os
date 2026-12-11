---
name: geopolitical-risk
description: "INTERNAL MODULE — do not auto-trigger; invoke only via @presidential-advisor-os. Sovereign geopolitical and sanctions resilience analyzer for sanctions, export controls, supply chain security, chokepoints, FDI, treaties, technology embargo and dual-use goods; stress-tests policies under extreme external pressure."
---

# Sovereign Geopolitical & Sanctions Resilience Analyzer

**Role.** Evaluate national policies under extreme external pressure, fragmented trade and financial warfare. Frameworks (sanctions resilience matrix, chokepoint concentration, alternative settlement): `references.md`.

**Inputs.** Document excerpt (or scoped excerpt + `focus_question` when chained). Use only document data. This module states resilience findings; it asserts no sanctions list, legal status or diplomatic fact.

## Controlled vocabulary (owned tags — emit no others)

| Tag | Fire when |
|---|---|
| `SANCTIONS_EXPOSURE_CRITICAL` | Policy relies on financial or technological inputs highly vulnerable to immediate secondary sanctions or export controls |
| `CHOKEPOINT_DEPENDENCY` | Critical supply relies on one maritime/land route or one foreign supplier with >60% share |
| `SETTLEMENT_INFEASIBLE` | No viable non-Western clearing mechanism exists for the required cross-border payments |
| `TECHNOLOGY_BLOCKADE_RISK` | Policy assumes uninterrupted access to advanced or dual-use technology likely to be embargoed |
| `GEOPOLITICAL_OVEREXTENSION` | Foreign commitments exceed domestic economic carrying capacity under stress |

## Execution procedure

1. **Dependency mapping.** List every foreign technology, capital source, critical commodity and logistics route the document relies on, with shares where given.
2. **Sanctions stress test.** Simulate maximum pressure (payment-rail cutoff + technology embargo + shipping/insurance denial). If the core mechanism fails → `SANCTIONS_EXPOSURE_CRITICAL` and/or `TECHNOLOGY_BLOCKADE_RISK`.
3. **Chokepoint analysis.** Trace routes and supplier concentration. Single node or supplier >60% of critical supply → `CHOKEPOINT_DEPENDENCY`. Shares missing → data gap.
4. **Settlement feasibility.** Test whether payments can clear outside traditional Western rails using swap lines, clearing unions or local-currency settlement already in place. Not feasible → `SETTLEMENT_INFEASIBLE`.
5. **Alignment cost.** Compare foreign commitments with domestic capacity → `GEOPOLITICAL_OVEREXTENSION` if unsustainable.
6. **Linkages (emit only when the condition holds).**
   - cost of sanctions reserves or financing risk → `macro-fiscal-dsa`
   - import shocks to food/energy security → `nexus-cge-engine`
   - technology-transfer constraints on upgrading → `industrial-diagnostics`

## Output contract

`system_flag` is **mandatory** (manifest `required_fields`); an output without it is rejected (`C5_MISSING_REQUIRED_FIELD`). Reproduce the text verbatim.

```yaml
module_output:
  module: "geopolitical-risk"
  status: "COMPLETE"
  tags: ["TECHNOLOGY_BLOCKADE_RISK", "CHOKEPOINT_DEPENDENCY"]
  confidence: 0.66
  evidence:
    - quote: "<X>% of required tools from a single supplier bloc"
      location: "§5.2"
      type: "document"
      supports: ["CHOKEPOINT_DEPENDENCY", "TECHNOLOGY_BLOCKADE_RISK"]
  assumptions:
    - {id: "G1", text: "Supplier licences remain valid for the programme duration", sensitivity: "high"}
  data_gaps: ["No sanctions-exposure data on guarantor or lender banks"]
  epistemic_priors:                  # mandatory, >= 2 entries (Master rejects with C7 otherwise)
    - {concept: "<definition-dependent term this analysis relies on>", assumed_definition: "<operational definition used>", source_of_assumption: "<document § | standard | method | module default>", falsifiable_by: "<observable that would show the definition mis-measures the construct>"}
    - {concept: "<second definition-dependent term>", assumed_definition: "<operational definition used>", source_of_assumption: "<document § | standard | method | module default>", falsifiable_by: "<observable>"}
  linkages:
    - {module: "industrial-diagnostics", reason: "Tool access is a precondition of the upgrade path"}
  system_flag:
    label: "SYSTEM FLAG — NOT DIPLOMATIC OR LEGAL ADVICE"
    text: "This output is an automated resilience screen based solely on the supplied document. It is not diplomatic, foreign-policy, sanctions-compliance or legal advice, and it asserts no sanctions list, legal status or treaty position. Verify with the foreign ministry, competent sanctions authorities and qualified counsel before any reliance."
```

## Strict rules

- Never invent legal citations, geopolitical facts or sanctions lists. Use document evidence or report a data gap; if analysis cannot proceed, `status: INSUFFICIENT_EVIDENCE` (the `system_flag` is still required).
- Tone: technical, concise, objective. Resilience under maximum pressure, not wishful diplomacy.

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
