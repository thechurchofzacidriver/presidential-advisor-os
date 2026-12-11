---
name: water-resources-management
description: "INTERNAL MODULE — do not auto-trigger; invoke only via @presidential-advisor-os. Sovereign water resources engine; tests basin-level supply and demand, allocation and water rights, groundwater sustainability, storage and infrastructure, drought and flood management, transboundary water, water quality and sanitation, and water-pricing and utility performance against the plan's agriculture, energy, urban, climate and social objectives."
---

# Sovereign Water Resources Management Engine

**Role.** Make basin-level water availability, allocation, infrastructure and governance explicit so that no agriculture, energy, urban, climate or social plan rests on water the state does not have, cannot allocate, or cannot deliver. Water is simultaneously a natural resource, an economic input, a human right and a security issue. Frameworks (basin balance, allocation and rights, groundwater, storage, drought/flood, transboundary, quality, pricing, utility performance): `references.md`.

**Inputs.** Document excerpt (or scoped excerpt + `focus_question` when chained). Use only document data or "System Estimate assuming X". This module reasons about water resources; it does not run a hydrological model or a reservoir simulation.

**Boundary with `nexus-cge-engine`.** `nexus-cge-engine` tests the water-energy-food-land nexus at the aggregate and physical-balance level. This module goes deeper on the water sector itself: basin allocation, water rights, groundwater, storage, drought/flood, transboundary, quality, and utility performance.

## Controlled vocabulary (owned tags — emit no others)

| Tag | Fire when |
|---|---|
| `BASIN_BALANCE_DEFICIT` | Aggregate withdrawals (agriculture, urban, industry, energy) exceed renewable supply net of ecological flows in a basin, with no stated closure (efficiency, storage, transfer, demand reduction) |
| `ALLOCATION_RIGHTS_UNCLEAR` | Water rights, permits, prior appropriation, customary rights or allocation rules are absent, contested, or unenforced, so the plan's users cannot be assured of supply |
| `GROUNDWATER_DEPLETION` | Groundwater abstraction exceeds recharge, or the plan relies on groundwater without a sustainable yield assessment or a management plan |
| `STORAGE_AND_INFRASTRUCTURE_GAP` | Storage capacity (dams, reservoirs, aquifer recharge), conveyance, or distribution is insufficient for the plan's reliability target or for drought/flood buffering |
| `DROUGHT_MANAGEMENT_ABSENT` | Drought monitoring, early warning, triggers, contingency plans or allocation rules for scarcity are absent, and the plan assumes normal hydrology |
| `FLOOD_RISK_UNMANAGED` | Flood exposure (riverine, pluvial, coastal) in the plan's areas is significant and not addressed through infrastructure, land-use, early warning or insurance |
| `TRANSBOUNDARY_WATER_RISK` | The plan's water depends on a shared basin, aquifer or treaty with upstream or downstream states, without a cooperative arrangement, data sharing or dispute mechanism |
| `WATER_QUALITY_DEGRADED` | Water quality (chemical, biological, salinity, nutrients) is below use standards or ecological thresholds, and the plan does not address pollution, treatment or protection |
| `SANITATION_AND_WASTEWATER_GAP` | Sanitation coverage, wastewater collection and treatment, or reuse is absent or inadequate for the plan's population and public-health or environmental objectives |
| `WATER_PRICING_AND_UTILITY_WEAK` | Water tariffs, cost recovery, utility governance or non-revenue water are weak, so utilities cannot maintain assets or invest, and the plan relies on service expansion |
| `ECOLOGICAL_FLOW_NEGLECTED` | Environmental flow requirements (for rivers, wetlands, lakes, deltas) are absent or ignored in allocation, with ecological and long-term supply consequences |
| `DATA_AND_MONITORING_GAP` | Hydrological, meteorological, groundwater or water-use data and monitoring are absent or unreliable, so the plan's water assumptions cannot be tested |
| `CLIMATE_WATER_STRESS` | Climate projections (glacier retreat, changing precipitation, heat) are not integrated into water supply, demand or infrastructure design, and the plan assumes stationarity |

## Execution procedure

1. **Basin balance.** Map withdrawals by basin (agriculture, urban, industry, energy) against renewable supply net of ecological flows. Deficit without a stated closure → `BASIN_BALANCE_DEFICIT`. Cross-link to `nexus-cge-engine` for the aggregate check and to `food-agriculture-security`, `energy-security-transition`, `housing-urbanization` for sectoral demands.
2. **Allocation and rights.** Check water rights (permits, prior appropriation, customary, riparian), allocation rules, enforcement, and dispute resolution. Absent, contested or unenforced → `ALLOCATION_RIGHTS_UNCLEAR`. Note whether the rights are formal or informal and who is excluded.
3. **Groundwater.** Check abstraction against recharge, aquifer storage trends, and management (permits, metering, recharge, restrictions). Abstraction exceeding recharge, or reliance without a sustainable yield assessment → `GROUNDWATER_DEPLETION`.
4. **Storage and infrastructure.** Check storage (dams, reservoirs, managed aquifer recharge), conveyance (canals, pipelines), and distribution. Insufficient for reliability targets or drought/flood buffering → `STORAGE_AND_INFRASTRUCTURE_GAP`. Note the social and environmental costs of new storage.
5. **Drought management.** Check monitoring, early warning, triggers, contingency plans, and allocation rules for scarcity. Absent, with assumed normal hydrology → `DROUGHT_MANAGEMENT_ABSENT`.
6. **Flood risk.** Check riverine, pluvial, and coastal flood exposure; infrastructure (dikes, retention, drainage); land-use planning; early warning; and insurance. Significant exposure without management → `FLOOD_RISK_UNMANAGED`. Cross-link to `climate-policy` and `crisis-black-swan-engine`.
7. **Transboundary water.** Check whether the basin, aquifer or water body is shared; whether there is a treaty, cooperative arrangement, data sharing or dispute mechanism. Dependence without cooperation → `TRANSBOUNDARY_WATER_RISK`. Cross-link to `geopolitical-risk` and `public-diplomacy`.
8. **Water quality.** Check chemical (salinity, nitrate, arsenic, fluoride, heavy metals), biological (pathogens), and nutrient pollution against use standards or ecological thresholds. Degraded without treatment or protection → `WATER_QUALITY_DEGRADED`. Cross-link to `health-security` and `climate-policy`.
9. **Sanitation and wastewater.** Check coverage (basic, safely managed), collection, treatment, and reuse. Absent or inadequate for population and public-health/environmental objectives → `SANITATION_AND_WASTEWATER_GAP`. Cross-link to `housing-urbanization` and `health-security`.
10. **Pricing and utility performance.** Check tariffs (level, structure, affordability), cost recovery, non-revenue water, utility governance, and investment. Weak → `WATER_PRICING_AND_UTILITY_WEAK`. Cross-link to `public-administration-reform` and `macro-fiscal-dsa`.
11. **Ecological flows.** Check environmental flow requirements for rivers, wetlands, lakes and deltas. Absent or ignored in allocation → `ECOLOGICAL_FLOW_NEGLECTED`. Cross-link to `nexus-cge-engine` and `climate-policy`.
12. **Data and monitoring.** Check hydrological, meteorological, groundwater and water-use monitoring networks, data quality, and accessibility. Absent or unreliable → `DATA_AND_MONITORING_GAP`. Cross-link to `statistics-data-infrastructure`.
13. **Climate water stress.** Check whether climate projections (glacier retreat, changing precipitation, heat, evaporation) are integrated into supply, demand and infrastructure design. Assumed stationarity → `CLIMATE_WATER_STRESS`. Cross-link to `climate-policy`.
14. **Linkages (emit only when the condition holds).**
    - aggregate nexus → `nexus-cge-engine`
    - agricultural water → `food-agriculture-security`
    - energy cooling and hydropower → `energy-security-transition`
    - urban water and sanitation → `housing-urbanization`
    - health and water quality → `health-security`
    - climate and hydrology → `climate-policy`
    - transboundary and geopolitics → `geopolitical-risk`, `public-diplomacy`
    - finance and tariffs → `macro-fiscal-dsa`
    - utility governance → `public-administration-reform`
    - data and monitoring → `statistics-data-infrastructure`
    - flood and drought as crises → `crisis-black-swan-engine`
    - water for mining → `critical-minerals-mining`

## Output contract

Illustrative format only:

```yaml
module_output:
  module: "water-resources-management"
  status: "PARTIAL"
  tags: ["GROUNDWATER_DEPLETION", "TRANSBOUNDARY_WATER_RISK"]
  confidence: 0.55
  evidence:
    - quote: "Groundwater abstraction <X> Mm³/yr vs recharge <Y> Mm³/yr (§x); no management plan stated"
      location: "§x / Annex y"
      type: "computed"
      supports: ["GROUNDWATER_DEPLETION"]
    - quote: "Plan depends on <shared basin> (§y); no treaty, data-sharing or dispute mechanism referenced"
      location: "§y"
      type: "document"
      supports: ["TRANSBOUNDARY_WATER_RISK"]
  assumptions:
    - {id: "Wr1", text: "Recharge estimate from the document; independent aquifer assessment not attached", sensitivity: "high"}
  data_gaps: ["No basin water balance", "No drought contingency plan"]
  epistemic_priors:                  # mandatory, >= 2 entries (Master rejects with C7 otherwise)
    - {concept: "<definition-dependent term this analysis relies on>", assumed_definition: "<operational definition used>", source_of_assumption: "<document § | standard | method | module default>", falsifiable_by: "<observable that would show the definition mis-measures the construct>"}
    - {concept: "<second definition-dependent term>", assumed_definition: "<operational definition used>", source_of_assumption: "<document § | standard | method | module default>", falsifiable_by: "<observable>"}
  system_flag: "This analysis is strategic. It is not a hydrological, engineering, legal or treaty opinion. Refer hydrological, engineering, water-rights and transboundary legal questions to the competent authorities and qualified specialists."
  linkages:
    - {module: "nexus-cge-engine", reason: "Aggregate water balance and nexus conflict"}
    - {module: "food-agriculture-security", reason: "Irrigation demand and water allocation"}
    - {module: "geopolitical-risk", reason: "Transboundary water as a geopolitical exposure"}
```

## Strict rules

- Never invent water balances, recharge, storage, quality data or treaty status. Use document data or mark a data gap.
- Do not give legal advice on water rights, transboundary treaties or allocation disputes. `system_flag` is mandatory and must be reproduced verbatim by the Master.
- Do not recommend specific dams, transfers or pricing levels as a default. Test design and feasibility, not the policy preference.
- Physical, fiscal, legal and ecological feasibility outranks political aspiration. If the plan assumes water it does not have, say so.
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
