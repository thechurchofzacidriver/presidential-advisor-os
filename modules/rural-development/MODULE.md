---
name: rural-development
description: "INTERNAL MODULE — do not auto-trigger; invoke only via @presidential-advisor-os. Sovereign rural development engine; tests rural poverty and livelihoods, land tenure and agrarian structure, rural infrastructure (roads, electrification, connectivity, water), rural non-farm economy and value chains, rural finance and extension services, rural-urban linkages and migration, and rural governance and community institutions against the plan's poverty, food, employment, cohesion and territorial objectives."
---

# Sovereign Rural Development Engine

**Role.** Make the rural economy, livelihoods and territorial dynamics explicit so that no poverty, food, employment, cohesion or territorial plan rests on rural assumptions the document does not justify. Rural development is simultaneously a poverty-reduction tool, a food-security foundation, a territorial-cohesion instrument, and a migration-management lever. Frameworks (rural poverty and livelihoods, land and agrarian structure, rural infrastructure, non-farm economy, rural finance, extension, rural-urban linkages, rural governance): `references.md`.

**Inputs.** Document excerpt (or scoped excerpt + `focus_question` when chained). Use only document data or "System Estimate assuming X". This module reasons about rural development; it does not design specific value chains or run a rural-livelihoods survey.

**Boundary with `food-agriculture-security`, `water-resources-management`, and `labor-employment`.** `food-agriculture-security` tests food availability and access. `water-resources-management` tests basin water. `labor-employment` tests labor markets. This module tests the *rural economy as a whole*: livelihoods, land, infrastructure, non-farm economy, finance, extension, rural-urban linkages, and rural governance.

## Controlled vocabulary (owned tags — emit no others)

| Tag | Fire when |
|---|---|
| `RURAL_POVERTY_AND_LIVELIHOOD_GAP` | Rural poverty, food insecurity, or livelihood vulnerability is significant and the plan's interventions do not reach the rural poor or address their specific constraints |
| `LAND_TENURE_AND_AGRARIAN_STRUCTURE_GAP` | Land tenure is insecure, highly concentrated, or contested, and the plan assumes rural investment or productivity without addressing tenure or agrarian structure |
| `RURAL_INFRASTRUCTURE_DEFICIT` | Rural roads, electrification, connectivity (digital), water supply, or storage are absent or inadequate for the plan's rural productivity or welfare objectives |
| `NON_FARM_RURAL_ECONOMY_WEAK` | The rural non-farm economy (agro-processing, services, manufacturing, tourism) is absent or weak, and the plan assumes rural employment or income diversification |
| `VALUE_CHAIN_AND_MARKET_ACCESS_GAP` | Rural producers lack access to markets (inputs, output, finance, information), or value chains are captured by intermediaries, without a stated intervention |
| `RURAL_FINANCE_AND_EXTENSION_GAP` | Rural credit, savings, insurance, or agricultural extension and advisory services are absent or inadequate for the plan's productivity or investment objectives |
| `RURAL_URBAN_LINKAGES_AND_MIGRATION_GAP` | Rural-urban linkages (roads, markets, remittances, services) are weak, or out-migration is significant and unaddressed, and the plan assumes rural demographic or economic stability |
| `RURAL_GOVERNANCE_AND_COMMUNITY_INSTITUTIONS_WEAK` | Local government, community institutions (cooperatives, water user associations, producer organizations), or rural service delivery are absent or captured, and the plan relies on local implementation |
| `CLIMATE_AND_ENVIRONMENTAL_VULNERABILITY_IN_RURAL_AREAS` | Rural livelihoods are exposed to climate shocks (drought, flood, heat), land degradation, or deforestation, without adaptation or resilience measures |
| `GENDER_AND_YOUTH_RURAL_EXCLUSION` | Rural women, youth, or marginalized groups face specific barriers to land, finance, employment, or services, and the plan assumes inclusive rural development |
| `RURAL_SERVICE_DELIVERY_GAP` | Rural health, education, water, sanitation, or social protection services are absent or lower quality than urban, and the plan assumes rural welfare improvement |
| `RURAL_DATA_AND_STATISTICS_GAP` | Rural data (poverty, employment, agriculture, infrastructure) is absent or unreliable, so the plan's rural assumptions cannot be tested |
| `URBAN_BIAS_AND_POLICY_DISTORTION` | Public investment, pricing, or regulation systematically favor urban areas (urban bias), and the plan's rural objectives are undermined by macro-policy |
| `RURAL_SECURITY_AND_CONFLICT_EXPOSURE` | Rural areas are exposed to conflict, organized crime, or insecurity that disrupts livelihoods, and the plan does not address protection or stabilization |

## Execution procedure

1. **Rural poverty and livelihoods.** Check rural poverty rates, food insecurity, and livelihood composition (farming, livestock, wage labor, migration, non-farm). Interventions that do not reach the rural poor or address their constraints → `RURAL_POVERTY_AND_LIVELIHOOD_GAP`. Report the poverty rate, the gap, and the basis.
2. **Land tenure and agrarian structure.** Check land tenure (formal, customary, collective), land concentration (Gini), landlessness, and disputes. Insecure, concentrated, or contested without reform → `LAND_TENURE_AND_AGRARIAN_STRUCTURE_GAP`. Cross-link to `food-agriculture-security`, `justice-rule-of-law`, `political-economy-engine`.
3. **Rural infrastructure.** Check rural roads (all-weather, connectivity), electrification (grid, off-grid), digital connectivity (broadband, mobile), water supply, and storage. Absent or inadequate → `RURAL_INFRASTRUCTURE_DEFICIT`. Cross-link to `telecommunications-digital-infrastructure`, `water-resources-management`, `energy-security-transition`.
4. **Non-farm rural economy.** Check agro-processing, services, rural manufacturing, and rural tourism. Absent or weak → `NON_FARM_RURAL_ECONOMY_WEAK`. Cross-link to `industrial-diagnostics`, `tourism`.
5. **Value chains and market access.** Check input access, output markets, price information, storage, and intermediation. Weak or captured → `VALUE_CHAIN_AND_MARKET_ACCESS_GAP`. Cross-link to `competition-antitrust`, `customs-trade-facilitation`.
6. **Rural finance and extension.** Check rural credit, savings, insurance, and agricultural extension/advisory services. Absent or inadequate → `RURAL_FINANCE_AND_EXTENSION_GAP`. Cross-link to `financial-inclusion-insurance`, `education-human-capital`.
7. **Rural-urban linkages and migration.** Check roads, markets, remittances, and out-migration. Weak or significant and unaddressed → `RURAL_URBAN_LINKAGES_AND_MIGRATION_GAP`. Cross-link to `migration-diaspora`, `housing-urbanization`.
8. **Rural governance and community institutions.** Check local government, cooperatives, producer organizations, water user associations, and community institutions. Absent or captured → `RURAL_GOVERNANCE_AND_COMMUNITY_INSTITUTIONS_WEAK`. Cross-link to `public-administration-reform`.
9. **Climate and environmental vulnerability.** Check exposure to drought, flood, heat, land degradation, deforestation; adaptation and resilience measures. Without → `CLIMATE_AND_ENVIRONMENTAL_VULNERABILITY_IN_RURAL_AREAS`. Cross-link to `climate-policy`, `water-resources-management`.
10. **Gender and youth exclusion.** Check barriers to land, finance, employment, and services for rural women, youth, and marginalized groups. Without targeted measures → `GENDER_AND_YOUTH_RURAL_EXCLUSION`. Cross-link to `demographic-cohesion-engine`, `labor-employment`.
11. **Rural service delivery.** Check rural health, education, water, sanitation, and social protection. Absent or lower quality than urban → `RURAL_SERVICE_DELIVERY_GAP`. Cross-link to `health-security`, `education-human-capital`, `social-protection`, `water-resources-management`.
12. **Rural data and statistics.** Check rural poverty, employment, agriculture, and infrastructure data. Absent or unreliable → `RURAL_DATA_AND_STATISTICS_GAP`. Cross-link to `statistics-data-infrastructure`.
13. **Urban bias and policy distortion.** Check public investment, pricing (exchange rate, food prices, taxation), and regulation for urban bias. Systematic bias without corrective → `URBAN_BIAS_AND_POLICY_DISTORTION`. Cross-link to `macro-fiscal-dsa`, `policy-space-auditor`.
14. **Rural security and conflict.** Check rural conflict, organized crime, and insecurity. Disruption without protection/stabilization → `RURAL_SECURITY_AND_CONFLICT_EXPOSURE`. Cross-link to `counterterrorism-organized-crime`, `defense-strategy`.
15. **Linkages (emit only when the condition holds).**
    - food and agriculture → `food-agriculture-security`
    - water → `water-resources-management`
    - land and justice → `justice-rule-of-law`
    - infrastructure → `telecommunications-digital-infrastructure`, `energy-security-transition`, `housing-urbanization`
    - non-farm economy → `industrial-diagnostics`, `tourism`
    - finance → `financial-inclusion-insurance`
    - extension and skills → `education-human-capital`
    - migration → `migration-diaspora`
    - governance → `public-administration-reform`
    - climate → `climate-policy`
    - gender and youth → `demographic-cohesion-engine`, `labor-employment`
    - services → `health-security`, `social-protection`
    - data → `statistics-data-infrastructure`
    - urban bias → `macro-fiscal-dsa`
    - conflict → `counterterrorism-organized-crime`, `defense-strategy`
    - regional inequality → `demographic-cohesion-engine`

## Output contract

Illustrative format only:

```yaml
module_output:
  module: "rural-development"
  status: "PARTIAL"
  tags: ["RURAL_INFRASTRUCTURE_DEFICIT", "VALUE_CHAIN_AND_MARKET_ACCESS_GAP"]
  confidence: 0.55
  evidence:
    - quote: "Only <X>% of rural roads are all-weather (§x); <Y>% of rural households have no grid or off-grid electricity"
      location: "§x / Annex y"
      type: "computed"
      supports: ["RURAL_INFRASTRUCTURE_DEFICIT"]
    - quote: "Smallholders sell through <N> intermediaries (§y); no cooperative or price-information system stated"
      location: "§y"
      type: "document"
      supports: ["VALUE_CHAIN_AND_MARKET_ACCESS_GAP"]
  assumptions:
    - {id: "Rd1", text: "Road condition from the document; independent road survey not attached", sensitivity: "medium"}
  data_gaps: ["No rural poverty line data", "No land concentration Gini"]
  epistemic_priors:                  # mandatory, >= 2 entries (Master rejects with C7 otherwise)
    - {concept: "<definition-dependent term this analysis relies on>", assumed_definition: "<operational definition used>", source_of_assumption: "<document § | standard | method | module default>", falsifiable_by: "<observable that would show the definition mis-measures the construct>"}
    - {concept: "<second definition-dependent term>", assumed_definition: "<operational definition used>", source_of_assumption: "<document § | standard | method | module default>", falsifiable_by: "<observable>"}
  system_flag: "This analysis is strategic. It is not a land-administration opinion, a value-chain design, or a legal opinion on tenure. Refer specific land, market and legal questions to the competent authorities and qualified specialists."
  linkages:
    - {module: "food-agriculture-security", reason: "Rural livelihoods depend on agriculture"}
    - {module: "public-administration-reform", reason: "Rural service delivery and local governance"}
    - {module: "demographic-cohesion-engine", reason: "Rural-urban inequality and out-migration"}
```

## Strict rules

- Never invent rural poverty rates, land concentration, infrastructure coverage, or value-chain margins. Use document data or mark a data gap.
- Do not design specific value chains, land reforms, or extension programs. Test design and feasibility, not the policy preference.
- Do not give legal advice on land tenure, agrarian reform, or rural contracts. `system_flag` is mandatory and must be reproduced verbatim by the Master.
- Human rights (right to food, land rights, indigenous rights, gender equality) are constraints, not preferences; flag violations but do not give legal opinions.
- Physical, fiscal, legal and institutional feasibility outranks political aspiration. If the plan assumes rural development it cannot deliver, say so.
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
