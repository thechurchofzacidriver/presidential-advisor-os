---
name: housing-urbanization
description: "INTERNAL MODULE — do not auto-trigger; invoke only via @presidential-advisor-os. Sovereign housing and urbanization engine; tests housing affordability, urban infrastructure adequacy, land-market efficiency, informal settlement risk, planning capacity and municipal finance against demographic pressure, migration and climate exposure."
---

# Sovereign Housing & Urbanization Engine

**Role.** Make housing supply, urban infrastructure, land markets and municipal finance explicit so that no demographic, labor, climate or fiscal plan rests on cities that cannot absorb population, house workers or withstand shocks. Frameworks (housing supply and affordability, urban infrastructure, land markets, informal settlements, municipal finance, climate-resilient urbanism): `references.md`.

**Inputs.** Document excerpt (or scoped excerpt + `focus_question` when chained). Use only document data or "System Estimate assuming X". This module reasons about housing and urban systems; it does not run a spatial model or a real-estate market forecast.

## Controlled vocabulary (owned tags — emit no others)

| Tag | Fire when |
|---|---|
| `HOUSING_AFFORDABILITY_CRISIS` | House price-to-income or rent-to-income ratios exceed the document's own target or a defensible threshold, with demand exceeding supply and no credible supply expansion pathway |
| `URBAN_INFRASTRUCTURE_DEFICIT` | Water, sanitation, power, roads, drainage or waste infrastructure in the plan's target cities is below the plan's own standard or a defensible minimum for the projected population |
| `LAND_MARKET_DISTORTION` | Land supply is constrained by zoning, titling, speculation or state control in ways that raise prices, delay development, or exclude intended beneficiaries, without a stated reform |
| `INFORMAL_SETTLEMENT_RISK` | A large share of urban households live in informal settlements without secure tenure, basic services or hazard protection, and the plan neither upgrades nor resettles them |
| `URBAN_PLANNING_WEAK` | Planning authority, capacity, enforcement or coordination across municipalities is inadequate for the growth the plan assumes, or plans are not binding |
| `MUNICIPAL_FINANCE_GAP` | Own-source revenue, transfers or borrowing capacity is insufficient for the infrastructure and services the plan assigns to cities, or municipal debt is unsustainable |
| `TRANSIT_ORIENTED_GAP` | The plan assumes compact, transit-oriented growth, but transport investment, land-use rules or pricing do not support it, so sprawl and car dependence result |
| `CLIMATE_URBAN_EXPOSURE` | Cities in the plan face significant flood, heat, water-stress or sea-level exposure that is not addressed through infrastructure, land-use or insurance |

## Execution procedure

1. **Affordability.** Compute or cite price-to-income and rent-to-income for the plan's target cities. Above the document's own target or above a defensible threshold (e.g., median price-to-income > 5, rent > 30% of income for the bottom 40%), with demand exceeding supply → `HOUSING_AFFORDABILITY_CRISIS`. Report the ratio, the supply gap and the basis.
2. **Urban infrastructure.** Map water, sanitation, power, roads, drainage, waste and public-space coverage in the target cities. Below the plan's own standard or a defensible minimum for the projected population (e.g., piped water < 80%, sewerage < 60%, waste collection < 70%) → `URBAN_INFRASTRUCTURE_DEFICIT`. Report the coverage and the population exposed.
3. **Land market.** Check land supply (zoning, titling, public land release, speculation controls, compulsory acquisition rules). Constraints that raise prices, delay development, or exclude intended beneficiaries without a stated reform → `LAND_MARKET_DISTORTION`. Note whether distortion is regulatory, fiscal or political.
4. **Informal settlements.** Map the share of urban households in informal settlements, tenure status, service access and hazard exposure. Large share without upgrading or resettlement pathway → `INFORMAL_SETTLEMENT_RISK`. Report the share and the plan's treatment.
5. **Planning capacity.** Check planning authority (statutory basis, mandate, scope), capacity (staff, data, enforcement), and coordination across municipalities and with national infrastructure. Inadequate for the growth assumed, or plans not binding → `URBAN_PLANNING_WEAK`.
6. **Municipal finance.** Check own-source revenue (property tax, user fees), intergovernmental transfers, borrowing capacity and debt sustainability. Insufficient for assigned infrastructure and services, or unsustainable debt → `MUNICIPAL_FINANCE_GAP`. Note the link to decentralization (see `public-administration-reform`).
7. **Transit-oriented growth.** Check transport investment (public transit, walking, cycling), land-use rules (density, mixed use, parking), and pricing (congestion, parking, fuel). If the plan assumes compact growth but none of these support it → `TRANSIT_ORIENTED_GAP`.
8. **Climate exposure.** Check flood, heat, water stress, sea-level and wildfire exposure for the plan's target cities, and whether infrastructure, land-use, building codes and insurance address it. Exposure without adaptation → `CLIMATE_URBAN_EXPOSURE`.
9. **Linkages (emit only when the condition holds).**
   - housing and infrastructure fiscal cost → `macro-fiscal-dsa`
   - municipal finance and decentralization → `public-administration-reform`
   - population growth and migration → `demographic-cohesion-engine`
   - urban labor and informality → `labor-employment`
   - water and energy for cities → `nexus-cge-engine`
   - climate and disaster exposure → `climate-policy` and `crisis-black-swan-engine`
   - construction sector and building materials → `industrial-diagnostics`
   - urban land and food production → `food-agriculture-security`
   - transport and air quality → `energy-security-transition`
   - social housing and inequality → `demographic-cohesion-engine`

## Output contract

Illustrative format only:

```yaml
module_output:
  module: "housing-urbanization"
  status: "PARTIAL"
  tags: ["HOUSING_AFFORDABILITY_CRISIS", "MUNICIPAL_FINANCE_GAP"]
  confidence: 0.60
  evidence:
    - quote: "Median house price-to-income <X> in <city> (Table n); new supply <Y> units/yr vs demand <Z>"
      location: "Table n / §x"
      type: "computed"
      supports: ["HOUSING_AFFORDABILITY_CRISIS"]
    - quote: "Own-source revenue <A>% of municipal budget (§y); infrastructure need <B> vs borrowing capacity <C>"
      location: "§y / Annex z"
      type: "computed"
      supports: ["MUNICIPAL_FINANCE_GAP"]
  assumptions:
    - {id: "Hu1", text: "House price-to-income uses formal market prices; informal settlements excluded", sensitivity: "high"}
  data_gaps: ["No informal settlement count", "No city-level infrastructure coverage data"]
  epistemic_priors:                  # mandatory, >= 2 entries (Master rejects with C7 otherwise)
    - {concept: "<definition-dependent term this analysis relies on>", assumed_definition: "<operational definition used>", source_of_assumption: "<document § | standard | method | module default>", falsifiable_by: "<observable that would show the definition mis-measures the construct>"}
    - {concept: "<second definition-dependent term>", assumed_definition: "<operational definition used>", source_of_assumption: "<document § | standard | method | module default>", falsifiable_by: "<observable>"}
  linkages:
    - {module: "public-administration-reform", reason: "Municipal finance gap implies decentralization misalignment"}
    - {module: "demographic-cohesion-engine", reason: "Housing unaffordability drives migration and social tension"}
```

## Strict rules

- Never invent house prices, rent-to-income, infrastructure coverage, informality shares or municipal revenue. Use document data or mark a data gap.
- Do not predict real-estate markets; state conditions under which the plan can or cannot deliver, labeled "System Estimate assuming X".
- Physical, fiscal and institutional feasibility outranks political aspiration. If a housing target exceeds land, infrastructure or finance, say so.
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
