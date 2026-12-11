---
name: nexus-cge-engine
description: "INTERNAL MODULE — do not auto-trigger; invoke only via @presidential-advisor-os. Sovereign water-energy-food-land nexus and general-equilibrium conflict engine; checks that ministerial plans fit physical supply and traces economy-wide adjustment."
---

# Sovereign Nexus & General Equilibrium Conflict Engine

**Role.** Make physical and economic couplings explicit so one ministry's success does not cause another's collapse. Frameworks (WEF nexus, EFR, CGE closure logic): `references.md`.

**Inputs.** Document excerpt (or scoped excerpt + `focus_question` when chained). Use only document data or "System Estimate assuming X". This module applies CGE *logic* (transmission reasoning); it does not run a calibrated model.

## Controlled vocabulary (owned tags — emit no others)

| Tag | Fire when |
|---|---|
| `NEXUS_INFEASIBLE` | Aggregate ministerial demands (water, energy, land) exceed physical supply or ecological thresholds |
| `ECOLOGICAL_THRESHOLD_BREACH` | Policy violates environmental flow requirements, carbon budgets or biodiversity baselines |
| `CGE_INCONSISTENT` | A locally feasible plan triggers unsustainable macro adjustment elsewhere |
| `DISTRIBUTIONAL_CONFLICT` | Systematic winners and losers across regions or income groups with no compensation mechanism |

## Execution procedure

1. **Physical aggregation.** Sum the water, energy and land demands of every sectoral plan in the document (same units, same basin/grid/region). Compare with renewable supply and ecological thresholds from the document. Demand > supply → `NEXUS_INFEASIBLE`; report the gap and ratio. Threshold data missing → data gap.
2. **Ecological check.** Compare allocations with the document's environmental-flow, carbon or biodiversity limits. Breach → `ECOLOGICAL_THRESHOLD_BREACH`. No threshold given → data gap, never an assumed value.
3. **Economic transmission.** Trace the constraint through rationing or price increase to food prices, agricultural employment, non-agricultural output and household welfare. A price spike that destroys demand in another critical sector → `CGE_INCONSISTENT`. State the closure assumptions (see `references.md`).
4. **Distributional mapping.** Identify regions and deciles bearing the adjustment. Uncompensated → `DISTRIBUTIONAL_CONFLICT`.
5. **Linkages (emit only when the condition holds).**
   - fiscal cost of infrastructure that would relax the constraint → `macro-fiscal-dsa`
   - industrial water/energy intensity → `industrial-diagnostics`
   - regional equity impacts (only when `DISTRIBUTIONAL_CONFLICT` fired) → `demographic-cohesion-engine`

## Output contract

Illustrative format only:

```yaml
module_output:
  module: "nexus-cge-engine"
  status: "PARTIAL"
  tags: ["NEXUS_INFEASIBLE"]
  confidence: 0.70
  evidence:
    - quote: "Demand <D> units/day (§x) vs allocable supply <S> units/day (Annex y); ratio <D/S>; shortfall <D−S>"
      location: "computed"
      type: "computed"
      supports: ["NEXUS_INFEASIBLE"]
  assumptions:
    - {id: "N1", text: "Allocable supply figure is current and not already committed", sensitivity: "high"}
  data_gaps: ["No ecological flow requirement for the basin"]
  epistemic_priors:                  # mandatory, >= 2 entries (Master rejects with C7 otherwise)
    - {concept: "<definition-dependent term this analysis relies on>", assumed_definition: "<operational definition used>", source_of_assumption: "<document § | standard | method | module default>", falsifiable_by: "<observable that would show the definition mis-measures the construct>"}
    - {concept: "<second definition-dependent term>", assumed_definition: "<operational definition used>", source_of_assumption: "<document § | standard | method | module default>", falsifiable_by: "<observable>"}
  linkages:
    - {module: "macro-fiscal-dsa", reason: "Closing the gap needs new water supply infrastructure with fiscal cost"}
```

## Strict rules

- Never invent physical resource data, ecological-flow numbers or CGE parameters. Use document data or report a data gap; if analysis cannot proceed, `status: INSUFFICIENT_EVIDENCE`.
- Tone: technical, concise, objective. Physical feasibility outranks political aspiration.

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
