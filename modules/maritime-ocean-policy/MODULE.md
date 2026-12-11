---
name: maritime-ocean-policy
description: "INTERNAL MODULE — do not auto-trigger; invoke only via @presidential-advisor-os. Sovereign maritime and ocean policy engine; tests maritime domain awareness, port and shipping dependency, chokepoint exposure, exclusive economic zone governance, fisheries and blue economy, naval coast-guard capacity, maritime boundary disputes and ocean governance alignment against the plan's trade, security, food and resource objectives."
---

# Sovereign Maritime & Ocean Policy Engine

**Role.** Make a state's access to the sea, its maritime infrastructure and its ocean governance position explicit so that no trade, security, food or resource plan rests on maritime assumptions the document does not justify. The maritime domain is simultaneously a trade corridor, a security arena, a resource base and a governance regime. Frameworks (maritime domain awareness, port and shipping dependency, chokepoints, EEZ governance, fisheries, blue economy, maritime boundaries, UNCLOS): `references.md`.

**Inputs.** Document excerpt (or scoped excerpt + `focus_question` when chained). Use only document data or "System Estimate assuming X". This module reasons about maritime policy; it does not run naval operational analysis or produce tactical guidance.

## Controlled vocabulary (owned tags — emit no others)

| Tag | Fire when |
|---|---|
| `MARITIME_DOMAIN_AWARENESS_GAP` | The plan assumes maritime security or enforcement but lacks MDA capability (AIS, radar, satellite, patrol, coordination) to detect, track or respond |
| `PORT_DEPENDENCY` | Trade or strategic supply relies on a small number of ports (domestic or foreign) or on a foreign operator, with no diversification, hinterland connection or sovereign fallback |
| `SHIPPING_FLEET_DEPENDENCY` | The plan relies on foreign-flag or foreign-owned shipping for strategic cargo (energy, food, minerals, defense) without flag-state capacity, charter options or contingency |
| `CHOKEPOINT_EXPOSURE` | Trade or supply routes pass through a maritime chokepoint (Strait of Hormuz, Bab el-Mandeb, Suez, Malacca, Panama, Bosphorus, Taiwan Strait) that is contested, blockable or subject to interdiction, with no rerouting or buffer plan |
| `EEZ_GOVERNANCE_WEAK` | Exclusive economic zone (EEZ) monitoring, enforcement, licensing or protection is inadequate relative to the resources (fisheries, hydrocarbons, minerals) and threats (IUU fishing, unauthorized survey, smuggling) |
| `FISHERIES_UNSUSTAINABLE` | Fisheries policy allows or ignores overfishing, IUU fishing, fleet overcapacity or habitat destruction, undermining food security, livelihoods or ecosystem health |
| `BLUE_ECONOMY_UNGOVERNED` | Blue-economy activities (fisheries, aquaculture, tourism, shipping, offshore energy, seabed mining, bioprospecting) are proposed without spatial planning, environmental assessment, licensing or benefit-sharing |
| `NAVAL_COAST_GUARD_CAPACITY_WEAK` | Naval or coast-guard capacity (patrol, interdiction, SAR, hydrography) is below the plan's own missions or a defensible minimum for EEZ and coastline size |
| `MARITIME_BOUNDARY_DISPUTE` | Maritime boundaries or overlapping claims are unresolved and the plan assumes access, resources or jurisdiction that depends on the disputed area |
| `OCEAN_GOVERNANCE_ALIGNMENT_RISK` | The state's position on UNCLOS, BBNJ (High Seas Treaty), IMO, FAO fisheries instruments or regional fisheries bodies constrains or excludes it from markets, partnerships or legal protection |
| `PORT_SECURITY_AND_RESILIENCE_GAP` | Ports lack security (ISPS), cybersecurity, climate resilience (sea-level, storm surge) or contingency planning for disruption |

## Execution procedure

1. **Maritime domain awareness.** Map MDA capabilities: AIS (terrestrial and satellite), coastal radar, patrol aircraft and vessels, satellite imagery, information fusion, and coordination with regional centers (ReCAAP, IFC, regional MDA). Capability below the plan's own missions or a defensible minimum → `MARITIME_DOMAIN_AWARENESS_GAP`. Report the capability and the gap.
2. **Port dependency.** Map trade volumes and strategic cargo by port (domestic and foreign transshipment). Concentration in a small number of ports, dependence on a foreign operator, or lack of hinterland connection without diversification or fallback → `PORT_DEPENDENCY`. Report the port, the share, and the exposure.
3. **Shipping fleet.** Check whether strategic cargo (energy, food, minerals, defense) moves on foreign-flag/foreign-owned vessels without flag-state capacity, charter options or contingency. Dependency → `SHIPPING_FLEET_DEPENDENCY`. Note flag registration, crewing and P&I exposure.
4. **Chokepoint exposure.** Map the plan's trade and supply routes through chokepoints (Hormuz, Bab el-Mandeb, Suez, Malacca, Panama, Bosphorus, Taiwan Strait, Danish Straits, etc.). Exposure to contestation, blockade or interdiction without rerouting, buffer or diplomatic mitigation → `CHOKEPOINT_EXPOSURE`. Report the chokepoint, the share, and the mitigation.
5. **EEZ governance.** Check EEZ monitoring, enforcement, licensing and protection against the resources (fisheries, hydrocarbons, minerals) and threats (IUU, unauthorized survey, smuggling). Inadequate relative to the resource base or the threat → `EEZ_GOVERNANCE_WEAK`. Note whether the EEZ is proclaimed, delimited or contested.
6. **Fisheries sustainability.** Check stock assessments, catch limits, fleet capacity, IUU enforcement, subsidies, and habitat protection. Policy that allows or ignores overfishing, IUU, overcapacity or habitat destruction → `FISHERIES_UNSUSTAINABLE`. Note the food-security and livelihood dimension.
7. **Blue economy governance.** For each blue-economy activity (fisheries, aquaculture, tourism, shipping, offshore energy, seabed mining, bioprospecting), check marine spatial planning, environmental assessment, licensing, benefit-sharing and cumulative impacts. Absent or fragmented → `BLUE_ECONOMY_UNGOVERNED`.
8. **Naval and coast-guard capacity.** Check patrol, interdiction, SAR, hydrography and enforcement capacity against the plan's own missions and EEZ/coastline size. Below target → `NAVAL_COAST_GUARD_CAPACITY_WEAK`.
9. **Maritime boundaries.** Check boundary status (delimitation agreements, overlapping claims, pending arbitration or ICJ cases). Unresolved claims that the plan assumes as access or jurisdiction → `MARITIME_BOUNDARY_DISPUTE`.
10. **Ocean governance alignment.** Check the state's position on UNCLOS (ratification, declarations, dispute-resolution reservations), BBNJ (High Seas Treaty, 2023), IMO instruments (MARPOL, SOLAS, ISPS), FAO fisheries instruments (PSMA, IPOA-IUU), and regional fisheries bodies. Alignment or rejection that constrains or excludes → `OCEAN_GOVERNANCE_ALIGNMENT_RISK`.
11. **Port security and resilience.** Check ISPS compliance, cybersecurity (port community systems, OT), climate resilience (sea-level, storm surge, flooding), and contingency planning. Absent or partial → `PORT_SECURITY_AND_RESILIENCE_GAP`.
12. **Linkages (emit only when the condition holds).**
    - defense and naval strategy → `defense-strategy`
    - trade and investment → `policy-space-auditor`
    - geopolitical and sanctions exposure → `geopolitical-risk`
    - critical minerals shipped by sea → `critical-minerals-mining`
    - energy imports by sea → `energy-security-transition`
    - food imports and fisheries → `food-agriculture-security`
    - climate and ocean acidification → `climate-policy`
    - cyber and port systems → `cyber-digital-sovereignty`
    - port cities and coastal urbanization → `housing-urbanization`
    - blue economy and industrial policy → `industrial-diagnostics`
    - maritime labor and seafarers → `labor-employment`
    - ocean science and technology → `tech-ai-governance`
    - maritime cooperation and diplomacy → `public-diplomacy`

## Output contract

Illustrative format only:

```yaml
module_output:
  module: "maritime-ocean-policy"
  status: "PARTIAL"
  tags: ["CHOKEPOINT_EXPOSURE", "FISHERIES_UNSUSTAINABLE"]
  confidence: 0.60
  evidence:
    - quote: "Trade through <chokepoint> is <X>% of <commodity> imports (§x); no rerouting or buffer stated"
      location: "§x / Annex y"
      type: "computed"
      supports: ["CHOKEPOINT_EXPOSURE"]
    - quote: "Catch limits set above <stock> MSY (§y); no IUU enforcement capacity stated"
      location: "§y"
      type: "document"
      supports: ["FISHERIES_UNSUSTAINABLE"]
  assumptions:
    - {id: "Ma1", text: "Trade share measured by tonnage; value share may differ", sensitivity: "medium"}
  data_gaps: ["No AIS coverage map", "No stock assessment for <stock>"]
  epistemic_priors:                  # mandatory, >= 2 entries (Master rejects with C7 otherwise)
    - {concept: "<definition-dependent term this analysis relies on>", assumed_definition: "<operational definition used>", source_of_assumption: "<document § | standard | method | module default>", falsifiable_by: "<observable that would show the definition mis-measures the construct>"}
    - {concept: "<second definition-dependent term>", assumed_definition: "<operational definition used>", source_of_assumption: "<document § | standard | method | module default>", falsifiable_by: "<observable>"}
  system_flag: "This analysis is strategic. It is not a naval operational plan, legal opinion on maritime boundaries, or fisheries management advice. Refer operational, legal and fisheries-management questions to the competent authorities."
  linkages:
    - {module: "defense-strategy", reason: "Chokepoint exposure implies naval/coast-guard mission"}
    - {module: "food-agriculture-security", reason: "Fisheries sustainability affects food security"}
    - {module: "geopolitical-risk", reason: "Chokepoint exposure is a sanctions and blockade risk"}
```

## Strict rules

- Never invent trade shares, chokepoint exposure, catch limits, stock assessments or EEZ resources. Use document data or mark a data gap.
- Do not produce naval operational plans, tactical guidance, or targeting analysis. This module analyzes strategy, infrastructure and governance, not operations.
- Do not give legal advice on maritime boundaries or UNCLOS disputes. `system_flag` is mandatory and must be reproduced verbatim by the Master.
- Do not recommend specific naval platforms, patrol vessels or port operators as a default. Test design and feasibility, not procurement choices.
- Physical, legal and fiscal feasibility outranks political aspiration. If the plan assumes access or capacity the state does not have, say so.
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
