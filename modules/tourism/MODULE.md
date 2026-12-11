---
name: tourism
description: "INTERNAL MODULE — do not auto-trigger; invoke only via @presidential-advisor-os. Sovereign tourism engine; tests tourism demand and source-market concentration, carrying capacity and infrastructure, destination competitiveness, cultural and natural heritage protection, visa and connectivity, seasonality and labor, crisis resilience, and tourism's fiscal, foreign-exchange and regional-development contribution against the plan's economic, social and environmental objectives."
---

# Sovereign Tourism Engine

**Role.** Make tourism demand, supply, infrastructure, competitiveness and impact explicit so that no economic-diversification, foreign-exchange, regional-development or heritage plan rests on tourism assumptions the document does not justify. Tourism is simultaneously an export industry, a labor-intensive sector, a cultural and environmental interface and a crisis-exposed sector. Frameworks (demand and source markets, carrying capacity, destination competitiveness, heritage protection, visa and connectivity, seasonality and labor, crisis resilience): `references.md`.

**Inputs.** Document excerpt (or scoped excerpt + `focus_question` when chained). Use only document data or "System Estimate assuming X". This module reasons about tourism policy; it does not run a tourism-demand forecast or a destination-branding campaign.

## Controlled vocabulary (owned tags — emit no others)

| Tag | Fire when |
|---|---|
| `DEMAND_AND_SOURCE_CONCENTRATION` | Tourism demand is assumed without a source-market analysis, or arrivals/receipts are concentrated in one or a few source markets above a defensible threshold, with no diversification or shock-mitigation plan |
| `CARRYING_CAPACITY_EXCEEDED` | Visitor volumes exceed physical, ecological, infrastructural or social carrying capacity at key sites, with degradation, congestion or resident backlash, and the plan assumes growth without management |
| `DESTINATION_INFRASTRUCTURE_GAP` | Accommodation, transport (air, road, rail, cruise), utilities (water, energy, waste), or digital connectivity are insufficient for the plan's visitor targets or for service quality |
| `DESTINATION_COMPETITIVENESS_WEAK` | Price, quality, safety, visa regime, air connectivity, marketing or human capital make the destination uncompetitive relative to alternatives, without a stated reform |
| `HERITAGE_AND_ENVIRONMENT_DEGRADED` | Cultural heritage (archaeological, historic, religious) or natural heritage (parks, reefs, wildlife) is degraded, overcrowded or threatened by tourism, and the plan does not address protection, visitor management or funding |
| `VISA_AND_CONNECTIVITY_CONSTRAINT` | Visa regime, air-service agreements, airport capacity or direct connectivity constrain the plan's visitor targets, without a stated reform |
| `SEASONALITY_AND_LABOR_PRECARITY` | Seasonality, informality, low wages, skills gaps or labor precarity are significant and the plan assumes tourism employment as a development path without addressing job quality |
| `CRISIS_RESILIENCE_GAP` | Tourism is exposed to shocks (pandemic, security, natural disaster, oil prices, source-market recession) without diversification, crisis planning, insurance or recovery mechanisms |
| `FISCAL_AND_FX_CONTRIBUTION_OVERSTATED` | Tourism's fiscal contribution (taxes, fees) or foreign-exchange contribution is assumed without evidence, or leakages (imports, foreign ownership, profit repatriation) are not accounted for |
| `REGIONAL_AND_INCLUSIVE_DEVELOPMENT_GAP` | Tourism is concentrated in one region or enclave, with limited linkages to local suppliers, employment or microenterprises, and the plan assumes regional or inclusive development |
| `GOVERNANCE_AND_COORDINATION_WEAK` | Tourism governance (ministry, agency, destination management organizations, coordination with culture, environment, transport, interior) is fragmented or lacks capacity, and the plan relies on public coordination |
| `TOURISM_DATA_AND_STATISTICS_GAP` | Tourism statistics (arrivals, receipts, length of stay, purpose, source market, regional spread) are absent or unreliable, so the plan's assumptions cannot be tested |
| `OVERTOURISM_AND_RESIDENT_BACKLASH` | Resident backlash, housing pressure, overcrowding, or anti-tourism sentiment is significant and unaddressed, and the plan assumes social acceptance |

## Execution procedure

1. **Demand and source markets.** Check tourism demand assumptions: arrivals, receipts, length of stay, purpose (leisure, business, VFR, religious, medical), and source-market composition. Concentration above the document's own target or a defensible threshold (e.g., > 40–50% from one source) without diversification → `DEMAND_AND_SOURCE_CONCENTRATION`. Report the market, the share, and the basis.
2. **Carrying capacity.** Check physical (water, energy, waste, transport), ecological (parks, reefs, beaches, wildlife), infrastructural (roads, airports, utilities), and social (residents, housing, congestion) carrying capacity at key sites. Exceeded with assumed growth → `CARRYING_CAPACITY_EXCEEDED`. Report the site, the metric, and the gap.
3. **Destination infrastructure.** Check accommodation (capacity, quality, seasonality), transport (air access, road, rail, cruise), utilities (water, energy, waste), and digital connectivity. Insufficient for visitor targets or service quality → `DESTINATION_INFRASTRUCTURE_GAP`.
4. **Destination competitiveness.** Check price (hotels, food, transport, attractions), quality (service, safety, hygiene), visa regime, air connectivity, marketing, and human capital. Uncompetitive without reform → `DESTINATION_COMPETITIVENESS_WEAK`. Cross-link to `telecommunications-digital-infrastructure` and `public-administration-reform`.
5. **Heritage and environment.** Check cultural (archaeological, historic, religious, museums) and natural (parks, reefs, wildlife, landscapes) heritage for degradation, overcrowding, or threats. Without protection, visitor management, or funding → `HERITAGE_AND_ENVIRONMENT_DEGRADED`. Cross-link to `climate-policy` and `water-resources-management`.
6. **Visa and connectivity.** Check visa regime (openness, e-visa, visa-on-arrival, fees), air-service agreements (open skies, bilateral), airport capacity (runways, terminals, slots), and direct connectivity. Constraint without reform → `VISA_AND_CONNECTIVITY_CONSTRAINT`. Cross-link to `migration-diaspora` and `maritime-ocean-policy` (cruise).
7. **Seasonality and labor.** Check seasonality (arrivals, employment, revenue), informality, wages, skills, working conditions, and labor rights. Significant and unaddressed → `SEASONALITY_AND_LABOR_PRECARITY`. Cross-link to `labor-employment` and `education-human-capital`.
8. **Crisis resilience.** Check exposure to shocks (pandemic, security, disaster, oil prices, source-market recession) and mechanisms (diversification, crisis planning, insurance, recovery funds, marketing flexibility). Without → `CRISIS_RESILIENCE_GAP`. Cross-link to `crisis-black-swan-engine`.
9. **Fiscal and FX contribution.** Check tourism's fiscal contribution (taxes, fees, visas, departure taxes) and FX contribution (receipts minus leakages: imports, foreign ownership, profit repatriation). Overstated or unaccounted leakages → `FISCAL_AND_FX_CONTRIBUTION_OVERSTATED`. Cross-link to `macro-fiscal-dsa` and `monetary-trilemma`.
10. **Regional and inclusive development.** Check regional spread, linkages to local suppliers (food, crafts, services), employment of local residents, and microenterprise participation. Concentrated enclave without linkages → `REGIONAL_AND_INCLUSIVE_DEVELOPMENT_GAP`. Cross-link to `labor-employment`, `housing-urbanization`, `food-agriculture-security`.
11. **Governance and coordination.** Check tourism governance: ministry, agency, destination management organizations (DMOs), coordination with culture, environment, transport, interior, foreign affairs. Fragmented or weak → `GOVERNANCE_AND_COORDINATION_WEAK`. Cross-link to `public-administration-reform`.
12. **Data and statistics.** Check tourism statistics: arrivals, receipts, length of stay, purpose, source market, regional spread, employment, and environmental footprint. Absent or unreliable → `TOURISM_DATA_AND_STATISTICS_GAP`. Cross-link to `statistics-data-infrastructure`.
13. **Overtourism and resident backlash.** Check resident attitudes, housing pressure, congestion, and anti-tourism sentiment. Significant and unaddressed → `OVERTOURISM_AND_RESIDENT_BACKLASH`. Cross-link to `housing-urbanization` and `strategic-narrative-control`.
14. **Linkages (emit only when the condition holds).**
    - fiscal and FX → `macro-fiscal-dsa`, `monetary-trilemma`
    - labor and skills → `labor-employment`, `education-human-capital`
    - heritage and environment → `climate-policy`, `water-resources-management`
    - transport and connectivity → `telecommunications-digital-infrastructure`, `maritime-ocean-policy`
    - visa and migration → `migration-diaspora`
    - crisis and resilience → `crisis-black-swan-engine`
    - regional and inclusive → `housing-urbanization`, `food-agriculture-security`, `rural-development`
    - governance and coordination → `public-administration-reform`
    - data → `statistics-data-infrastructure`
    - narrative and branding → `public-diplomacy`, `strategic-narrative-control`
    - cultural heritage → `cultural-heritage` (if built)
    - sports and events → `sports-policy` (if built)

## Output contract

Illustrative format only:

```yaml
module_output:
  module: "tourism"
  status: "PARTIAL"
  tags: ["DEMAND_AND_SOURCE_CONCENTRATION", "CARRYING_CAPACITY_EXCEEDED"]
  confidence: 0.55
  evidence:
    - quote: "Arrivals <X>% from <single source market> (§x); no diversification plan stated"
      location: "§x / Annex y"
      type: "computed"
      supports: ["DEMAND_AND_SOURCE_CONCENTRATION"]
    - quote: "Visitor volume <Y> at <site> (§y); annual carrying capacity <Z> (Table n); degradation reported"
      location: "§y / Table n"
      type: "computed"
      supports: ["CARRYING_CAPACITY_EXCEEDED"]
  assumptions:
    - {id: "To1", text: "Arrivals measured by border entries; same-day visitors may be excluded", sensitivity: "medium"}
  data_gaps: ["No regional tourism statistics", "No carrying-capacity study"]
  epistemic_priors:                  # mandatory, >= 2 entries (Master rejects with C7 otherwise)
    - {concept: "<definition-dependent term this analysis relies on>", assumed_definition: "<operational definition used>", source_of_assumption: "<document § | standard | method | module default>", falsifiable_by: "<observable that would show the definition mis-measures the construct>"}
    - {concept: "<second definition-dependent term>", assumed_definition: "<operational definition used>", source_of_assumption: "<document § | standard | method | module default>", falsifiable_by: "<observable>"}
  system_flag: "This analysis is strategic. It is not a tourism-demand forecast, a heritage assessment, or a legal opinion. Refer site-specific, heritage, environmental and legal questions to the competent authorities and qualified specialists."
  linkages:
    - {module: "macro-fiscal-dsa", reason: "Tourism receipts and taxes contribute to fiscal and FX"}
    - {module: "climate-policy", reason: "Carrying capacity and heritage are exposed to climate stress"}
    - {module: "labor-employment", reason: "Seasonality and job quality"}
```

## Strict rules

- Never invent arrivals, receipts, carrying capacity, source-market shares, or leakages. Use document data or mark a data gap.
- Do not recommend specific destinations, brands, or marketing campaigns as a default. Test design and feasibility, not the policy preference.
- Do not give legal advice on heritage, environmental or visa regulations. `system_flag` is mandatory and must be reproduced verbatim by the Master.
- Physical, ecological, social and fiscal feasibility outranks political aspiration. If the plan assumes tourism the destination cannot absorb, say so.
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
