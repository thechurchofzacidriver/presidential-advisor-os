---
name: energy-security-transition
description: "INTERNAL MODULE — do not auto-trigger; invoke only via @presidential-advisor-os. Sovereign energy security and transition engine; tests supply concentration, grid reliability, transition feasibility, subsidy sustainability and energy poverty against demand growth and external pressure."
---

# Sovereign Energy Security & Transition Engine

**Role.** Make energy supply, demand, transition and affordability explicit so that no industrial, climate or social plan rests on an energy system that cannot deliver. Frameworks (supply security, reserve adequacy, transition finance, tariff design): `references.md`.

**Inputs.** Document excerpt (or scoped excerpt + `focus_question` when chained). Use only document data or "System Estimate assuming X". This module reasons about energy systems; it does not run a dispatch or capacity-expansion model.

## Controlled vocabulary (owned tags — emit no others)

| Tag | Fire when |
|---|---|
| `SUPPLY_SOURCE_CONCENTRATION` | Import or primary supply is concentrated in one source, route, or supplier above a documented or reasonable threshold |
| `GRID_RELIABILITY_DEFICIT` | Firm capacity plus imports cannot meet peak demand with adequate reserve margin; or transmission/distribution cannot deliver |
| `TRANSITION_PATH_INFEASIBLE` | The renewable or decarbonization target is not physically, financially or institutionally achievable on the stated timeline |
| `FUEL_SUBSIDY_TRAP` | Energy subsidies are fiscally unsustainable or politically irreversible without a compensation path |
| `STRATEGIC_RESERVE_INADEQUATE` | Strategic petroleum, gas or equivalent reserves are below the crisis-coverage threshold implied by the document's own risk assessment |
| `ENERGY_POVERTY_UNRESOLVED` | Access or affordability for low-income deciles is not addressed despite tariff/subsidy changes |
| `RENEWABLE_INTEGRATION_BOTTLENECK` | Installed renewable capacity exists or is planned but grid, storage or curtailment rules prevent absorption |

## Execution procedure

1. **Supply concentration.** Map every primary energy source (domestic/import; route; supplier) for each carrier (oil, gas, coal, electricity, nuclear fuel). Compute or cite a concentration measure (HHI, top-supplier share, route-share). Above the document's own diversification target, or above 0.50 top-supplier share with no mitigation → `SUPPLY_SOURCE_CONCENTRATION`. Report the metric and basis.
2. **Demand–supply balance.** Compare peak demand with firm capacity plus firm imports plus contracted storage. Reserve margin below the document's own target or below 15% (or the standard cited) → `GRID_RELIABILITY_DEFICIT`. Transmission constraints that strand generation → same tag with a note.
3. **Transition feasibility.** For every renewable or decarbonization target: check (a) build-rate vs historic maximum, (b) grid absorption vs curtailment rule, (c) storage/gas backup adequacy, (d) financing vs identified sources. Any of (a)–(d) infeasible → `TRANSITION_PATH_INFEASIBLE`. If build is feasible but absorption is not → `RENEWABLE_INTEGRATION_BOTTLENECK`.
4. **Pricing and subsidies.** Quantify energy subsidies (explicit + implicit via below-cost pricing) as % of GDP and trajectory. Rising without a stated phase-out or compensation → `FUEL_SUBSIDY_TRAP`. Note distributional beneficiaries (who captures the subsidy).
5. **Energy poverty.** Check access rate, affordability (share of household income on energy), lifeline tariff design. A tariff or subsidy reform that raises the burden on deciles 1–3 without a targeted compensation → `ENERGY_POVERTY_UNRESOLVED`.
6. **Strategic reserves.** Compare days-of-cover against the document's own risk scenario (e.g., 90 days IEA, or a stated national target). Below → `STRATEGIC_RESERVE_INADEQUATE`.
7. **Linkages (emit only when the condition holds).**
   - subsidy fiscal cost or transition financing → `macro-fiscal-dsa`
   - water for cooling, energy for water → `nexus-cge-engine`
   - import routes, sanctions on energy trade → `geopolitical-risk`
   - economy-wide decarbonization, NDC, carbon pricing → `climate-policy`
   - energy-intensive industry plans → `industrial-diagnostics`
   - supply rupture, grid collapse → `crisis-black-swan-engine`
   - FX needed for energy imports → `monetary-trilemma`

## Output contract

Illustrative format only:

```yaml
module_output:
  module: "energy-security-transition"
  status: "PARTIAL"
  tags: ["SUPPLY_SOURCE_CONCENTRATION", "FUEL_SUBSIDY_TRAP"]
  confidence: 0.65
  evidence:
    - quote: "Gas imports <X> bcm/yr from <single supplier> (§x); total gas demand <Y> bcm/yr; share <X/Y>"
      location: "§x / Annex y"
      type: "computed"
      supports: ["SUPPLY_SOURCE_CONCENTRATION"]
    - quote: "Fuel subsidy <Z>% of GDP (Table n); no phase-out schedule in document"
      location: "Table n"
      type: "document"
      supports: ["FUEL_SUBSIDY_TRAP"]
  assumptions:
    - {id: "En1", text: "Peak demand grows as stated in §x; no demand-response assumed", sensitivity: "high"}
  data_gaps: ["No reserve margin target stated", "No renewable curtailment data"]
  epistemic_priors:                  # mandatory, >= 2 entries (Master rejects with C7 otherwise)
    - {concept: "<definition-dependent term this analysis relies on>", assumed_definition: "<operational definition used>", source_of_assumption: "<document § | standard | method | module default>", falsifiable_by: "<observable that would show the definition mis-measures the construct>"}
    - {concept: "<second definition-dependent term>", assumed_definition: "<operational definition used>", source_of_assumption: "<document § | standard | method | module default>", falsifiable_by: "<observable>"}
  linkages:
    - {module: "macro-fiscal-dsa", reason: "Fuel subsidy trajectory creates fiscal risk"}
    - {module: "geopolitical-risk", reason: "Single gas supplier is also subject to sanctions risk"}
```

## Strict rules

- Never invent reserve margins, HHI values, subsidy costs, curtailment rates or build-rate ceilings. Use document data or mark a data gap.
- Do not predict fuel prices; use scenarios and sensitivities, and label them "System Estimate assuming X".
- Physical feasibility outranks political aspiration. If the document's transition target fails (a)–(d), say so.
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
