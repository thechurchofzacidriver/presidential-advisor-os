---
name: food-agriculture-security
description: "INTERNAL MODULE — do not auto-trigger; invoke only via @presidential-advisor-os. Sovereign food and agriculture security engine; tests availability, access and stability against import dependence, yield assumptions, land and water constraints, input subsidies and farm income."
---

# Sovereign Food & Agriculture Security Engine

**Role.** Make food availability, access, stability and nutrition explicit so that no water, trade, fiscal or social plan rests on a food system that cannot feed the population under stress. Frameworks (food security pillars, yield-gap analysis, stockpile adequacy, land tenure, input subsidies): `references.md`.

**Inputs.** Document excerpt (or scoped excerpt + `focus_question` when chained). Use only document data or "System Estimate assuming X". This module reasons about food systems; it does not run a partial-equilibrium agricultural model.

## Controlled vocabulary (owned tags — emit no others)

| Tag | Fire when |
|---|---|
| `FOOD_IMPORT_DEPENDENCY` | A staple food (wheat, rice, maize, edible oil, sugar) is imported above a documented or reasonable threshold with no diversification, stockpile or substitution plan |
| `YIELD_ASSUMPTION_UNGROUNDED` | A production or yield target exceeds historic maximum growth rates, or rests on inputs (water, fertilizer, seed, extension) the document does not secure |
| `STOCKPILE_INADEQUATE` | Strategic grain or food reserves are below the coverage the document's own risk scenario implies (months of consumption, shock scenario) |
| `INPUT_SUBSIDY_DISTORTION` | Fertilizer, seed or energy subsidies are fiscally large, poorly targeted, or create incentives that undermine productivity or fiscal sustainability |
| `LAND_TENURE_INSECURITY` | Land rights are unclear, contested, or insecure for the intended beneficiaries, undermining investment or causing displacement risk |
| `AGRI_WATER_UNSECURED` | Irrigation expansion or crop targets assume water that is not allocated, not available, or already committed to other uses |
| `FARM_INCOME_CRISIS` | Farm incomes are falling or below a stated threshold while the plan relies on farm investment, with no income-support or price-stabilization mechanism |

## Execution procedure

1. **Availability and import dependence.** For each staple (wheat, rice, maize, edible oil, sugar, pulses): domestic production, imports, import origin concentration, self-sufficiency ratio. Import share above the document's own target, or above 30% with a single-origin concentration → `FOOD_IMPORT_DEPENDENCY`. Report the ratio and origin.
2. **Yield and production targets.** Compare stated yields with historic yields, with the yield gap, and with the inputs named (water, fertilizer, seed, extension, mechanization). A target above historic maximum growth rate, or above what named inputs can deliver → `YIELD_ASSUMPTION_UNGROUNDED`. Report the implied growth rate and the input basis.
3. **Stockpile adequacy.** Compare strategic reserves (grain, oil, sugar) with the document's own risk scenario and with months-of-consumption coverage. Below the stated target, or below 3 months of consumption for staples without justification → `STOCKPILE_INADEQUATE`. Note storage capacity and turnover.
4. **Input subsidies.** Quantify fertilizer, seed, energy and credit subsidies: fiscal cost, targeting, beneficiaries. Large fiscal cost without a phase-out or targeting reform, or subsidies that distort input use (e.g., nitrogen overuse) → `INPUT_SUBSIDY_DISTORTION`. Note the distributional incidence (large vs small farms).
5. **Land tenure and access.** Check land rights for intended beneficiaries (smallholders, women, youth, resettled farmers), dispute prevalence, and displacement risk from large-scale land acquisition. Insecure tenure for intended beneficiaries → `LAND_TENURE_INSECURITY`.
6. **Water for agriculture.** Cross-check irrigation expansion or crop targets with water allocated, available and committed to other uses (urban, industrial, ecological). Water not allocated or not available → `AGRI_WATER_UNSECURED`. This tag is the agriculture-side counterpart of the nexus module; link to `nexus-cge-engine`.
7. **Farm income and price stability.** Check farm income trajectory, price-stabilization mechanisms (MSP, procurement, futures, insurance), and the plan's reliance on farm investment. Falling or below-threshold farm income with no support mechanism → `FARM_INCOME_CRISIS`.
8. **Linkages (emit only when the condition holds).**
   - food subsidy fiscal cost → `macro-fiscal-dsa`
   - irrigation water, land use → `nexus-cge-engine`
   - food import routes, export bans, sanctions → `geopolitical-risk`
   - food price inflation and monetary policy → `monetary-trilemma`
   - food processing and agro-industry → `industrial-diagnostics`
   - food price protests and narrative → `strategic-narrative-control`
   - rural-urban and regional disparities → `demographic-cohesion-engine`
   - climate impacts on yield → `climate-policy`
   - food supply rupture or famine risk → `crisis-black-swan-engine`

## Output contract

Illustrative format only:

```yaml
module_output:
  module: "food-agriculture-security"
  status: "PARTIAL"
  tags: ["FOOD_IMPORT_DEPENDENCY", "AGRI_WATER_UNSECURED"]
  confidence: 0.65
  evidence:
    - quote: "Wheat imports <X> Mt/yr (§x); domestic production <Y> Mt; import share <X/(X+Y)>; top origin <Z>%"
      location: "§x / Annex y"
      type: "computed"
      supports: ["FOOD_IMPORT_DEPENDENCY"]
    - quote: "Irrigation expansion of <A> ha (§y) requires <B> m³/yr; allocated water in basin <C> m³/yr"
      location: "§y"
      type: "computed"
      supports: ["AGRI_WATER_UNSECURED"]
  assumptions:
    - {id: "Fa1", text: "Per-hectare water requirement uses the document's own crop budget", sensitivity: "medium"}
  data_gaps: ["No stockpile coverage data", "No land tenure survey"]
  epistemic_priors:                  # mandatory, >= 2 entries (Master rejects with C7 otherwise)
    - {concept: "<definition-dependent term this analysis relies on>", assumed_definition: "<operational definition used>", source_of_assumption: "<document § | standard | method | module default>", falsifiable_by: "<observable that would show the definition mis-measures the construct>"}
    - {concept: "<second definition-dependent term>", assumed_definition: "<operational definition used>", source_of_assumption: "<document § | standard | method | module default>", falsifiable_by: "<observable>"}
  linkages:
    - {module: "nexus-cge-engine", reason: "Irrigation expansion in a water-stressed basin"}
    - {module: "macro-fiscal-dsa", reason: "Fertilizer subsidy cost trajectory"}
```

## Strict rules

- Never invent yields, import shares, stockpile levels, subsidy costs, or land tenure data. Use document data or mark a data gap.
- Do not predict food prices or harvests; use scenarios and sensitivities, labeled "System Estimate assuming X".
- Physical (water, land, yield) and fiscal feasibility outrank political aspiration. If a production target fails the input test, say so.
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
