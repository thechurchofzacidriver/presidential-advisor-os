---
name: arctic-antarctic-policy
description: "INTERNAL MODULE — do not auto-trigger; invoke only via @presidential-advisor-os. Sovereign Arctic and Antarctic policy engine; tests polar governance and legal frameworks, territorial claims and sovereignty, scientific research presence, environmental protection, shipping and infrastructure, resource extraction, Indigenous rights and community interests, search-and-rescue and emergency response, and military/strategic presence against the plan's sovereignty, security, scientific, environmental and diplomatic objectives."
---

# Sovereign Arctic & Antarctic Policy Engine

**Role.** Make a state's polar interests, legal position, scientific presence and governance obligations explicit so that no sovereignty, security, scientific, environmental or diplomatic plan rests on polar assumptions the document does not justify. The polar regions are simultaneously a governance regime (UNCLOS, Svalbard Treaty, Antarctic Treaty System), a scientific frontier, a strategic space (shipping, resources, military), an environmental barometer, and an Indigenous and community arena. Frameworks (polar governance, sovereignty and claims, science, environmental protection, shipping and infrastructure, resources, Indigenous rights, search-and-rescue, military/strategic): `references.md`.

**Inputs.** Document excerpt (or scoped excerpt + `focus_question` when chained). Use only document data or "System Estimate assuming X". This module reasons about polar policy; it does not give legal opinions on territorial claims, produce operational military plans, or adjudicate Indigenous rights.

**Boundary with `maritime-ocean-policy`, `geopolitical-risk`, `climate-policy`, `defense-strategy`, `critical-minerals-mining`.** Those modules cover oceans, geopolitics, climate, defense, and minerals. This module focuses on the *polar-specific regimes and dynamics*: Arctic Council, Antarctic Treaty System, Svalbard, UNCLOS Article 234, IMO Polar Code, and the specific science, infrastructure, Indigenous and strategic dimensions of the poles.

## Controlled vocabulary (owned tags — emit no others)

| Tag | Fire when |
|---|---|
| `POLAR_GOVERNANCE_AND_LEGAL_FRAMEWORK_GAP` | The plan's relationship to polar legal regimes (Antarctic Treaty System, Svalbard Treaty, UNCLOS Art. 234, Arctic Council, IMO Polar Code, CCAMLR, IWC) is absent, ambiguous, or not compliant, and the plan relies on polar access, rights, or activities |
| `SOVEREIGNTY_AND_CLAIMS_UNCLEAR` | Territorial claims, continental-shelf submissions, or sovereignty disputes (Arctic Ocean, Svalbard, Antarctic claims) are ambiguous or contested, and the plan assumes access or rights that depend on them |
| `SCIENTIFIC_PRESENCE_AND_RESEARCH_CAPACITY_WEAK` | Polar research stations, icebreakers, scientific programs, or data are absent, under-resourced or dependent on foreign partners, and the plan relies on scientific presence or polar evidence |
| `ENVIRONMENTAL_PROTECTION_AND_ECOSYSTEM_GAP` | Environmental protection (marine protected areas, EIA, oil-spill response, wildlife, permafrost, climate) is absent or inadequate for the plan's activities, and the plan relies on polar environmental conditions |
| `SHIPPING_AND_INFRASTRUCTURE_DEPENDENCY` | Polar shipping (Northern Sea Route, Northwest Passage, Antarctic tourism), ports, icebreakers, or search-and-rescue infrastructure are absent, single-source, or unsafe, and the plan relies on polar logistics |
| `RESOURCE_EXTRACTION_AND_ENVIRONMENTAL_RISK` | Oil, gas, minerals, or fisheries in polar regions are proposed or assumed without a legal basis, environmental assessment, or technology for safe extraction |
| `INDIGENOUS_AND_COMMUNITY_RIGHTS_GAP` | Indigenous peoples (Inuit, Sámi, Nenets, Chukchi, and others) or local communities are excluded from decision-making, benefit-sharing, or impact assessment, and the plan assumes their cooperation or affected interests |
| `SEARCH_AND_RESCUE_AND_EMERGENCY_RESPONSE_GAP` | Polar search-and-rescue (SAR), oil-spill response, medical evacuation, or emergency response are absent or inadequate for the plan's activities |
| `MILITARY_AND_STRATEGIC_PRESENCE_RISK` | Military or strategic presence (bases, patrols, exercises, A2/AD) in polar regions is significant and unaddressed, or the plan assumes stability without a strategic assessment |
| `ARCTIC_COUNCIL_AND_COOPERATION_ENGAGEMENT_GAP` | The state's engagement with the Arctic Council, Antarctic Treaty Consultative Meeting (ATCM), CCAMLR, or regional cooperation is absent, suspended, or misaligned, and the plan relies on polar diplomacy |
| `CLIMATE_AND_PERMAFROST_IMPACT_GAP` | Climate change, permafrost thaw, sea-ice loss, or ocean acidification in polar regions is significant and unaddressed, with infrastructure, ecosystem, and community impacts |
| `POLAR_DATA_AND_MONITORING_GAP` | Polar data (ice, climate, biodiversity, shipping, fisheries), monitoring networks, or early-warning systems are absent, so the plan's polar assumptions cannot be tested |
| `POLAR_TOURISM_AND_SAFETY_GAP` | Polar tourism (Antarctic cruises, Arctic expeditions) is significant and unregulated, with safety, environmental, and search-and-rescue risks |
| `FOREIGN_POLAR_PRESENCE_AND_INFLUENCE_RISK` | Foreign states' polar presence (research, infrastructure, military, resource) is significant and the plan neither engages nor addresses the strategic implications |
| `POLAR_FISHERIES_AND_LIVING_RESOURCES_GAP` | Polar fisheries (Arctic, Southern Ocean) are significant and the plan does not address governance (CCAMLR, IWC), sustainability, or enforcement |
| `INDIGENOUS_KNOWLEDGE_AND_CO_PRODUCTION_GAP` | Indigenous and local knowledge (traditional ecological knowledge) is not integrated into polar research, monitoring, or decision-making, and the plan assumes scientific or policy legitimacy |

## Execution procedure

1. **Governance and legal framework.** Check the plan's relationship to: Antarctic Treaty System (1959, Madrid Protocol 1991), Svalbard Treaty (1920), UNCLOS (Art. 234 ice-covered waters, Art. 76 continental shelf), Arctic Council (1996), IMO Polar Code (2014/2017), CCAMLR (1982), and IWC (1946). Absent, ambiguous, or non-compliant → `POLAR_GOVERNANCE_AND_LEGAL_FRAMEWORK_GAP`. Report the regime, the position, and the gap.
2. **Sovereignty and claims.** Check territorial claims (Arctic Ocean coastal states, Antarctic claimant states), continental-shelf submissions (CLCS), Svalbard interpretation, and disputes. Ambiguous or contested → `SOVEREIGNTY_AND_CLAIMS_UNCLEAR`. Cross-link to `maritime-ocean-policy` and `geopolitical-risk`.
3. **Scientific presence.** Check research stations, icebreakers, scientific programs, data, and partnerships. Weak or dependent → `SCIENTIFIC_PRESENCE_AND_RESEARCH_CAPACITY_WEAK`. Cross-link to `education-human-capital` and `space-policy` (for Earth observation).
4. **Environmental protection.** Check MPAs, EIA, oil-spill response, wildlife, permafrost, and climate. Gap → `ENVIRONMENTAL_PROTECTION_AND_ECOSYSTEM_GAP`. Cross-link to `climate-policy` and `water-resources-management`.
5. **Shipping and infrastructure.** Check Northern Sea Route, Northwest Passage, Antarctic tourism, ports, icebreakers, SAR, and logistics. Dependency or gap → `SHIPPING_AND_INFRASTRUCTURE_DEPENDENCY`. Cross-link to `maritime-ocean-policy` and `telecommunications-digital-infrastructure`.
6. **Resource extraction.** Check oil, gas, minerals, and fisheries: legal basis (Art. 234, Madrid Protocol, CCAMLR), environmental assessment, technology, and safety. Without → `RESOURCE_EXTRACTION_AND_ENVIRONMENTAL_RISK`. Cross-link to `critical-minerals-mining`, `energy-security-transition`, `food-agriculture-security`.
7. **Indigenous and community rights.** Check Inuit, Sámi, Nenets, Chukchi, and other Arctic Indigenous peoples; local communities. Excluded from decisions, benefits, or impact assessment → `INDIGENOUS_AND_COMMUNITY_RIGHTS_GAP`. Cross-link to `demographic-cohesion-engine`, `justice-rule-of-law`.
8. **Search and rescue.** Check polar SAR, oil-spill response, medical evacuation, and emergency response. Gap → `SEARCH_AND_RESCUE_AND_EMERGENCY_RESPONSE_GAP`. Cross-link to `crisis-black-swan-engine`, `humanitarian-response`.
9. **Military and strategic presence.** Check bases, patrols, exercises, A2/AD, and strategic assessment. Significant and unaddressed → `MILITARY_AND_STRATEGIC_PRESENCE_RISK`. Cross-link to `defense-strategy`, `geopolitical-risk`, `arms-control`.
10. **Arctic Council and cooperation.** Check engagement with Arctic Council (members, observers, Indigenous Permanent Participants), ATCM, CCAMLR, and regional bodies. Absent, suspended, or misaligned → `ARCTIC_COUNCIL_AND_COOPERATION_ENGAGEMENT_GAP`. Cross-link to `public-diplomacy`.
11. **Climate and permafrost.** Check climate change, permafrost thaw, sea-ice loss, ocean acidification; infrastructure, ecosystem, and community impacts. Unaddressed → `CLIMATE_AND_PERMAFROST_IMPACT_GAP`. Cross-link to `climate-policy`.
12. **Polar data and monitoring.** Check ice, climate, biodiversity, shipping, and fisheries data; monitoring networks; early warning. Gap → `POLAR_DATA_AND_MONITORING_GAP`. Cross-link to `statistics-data-infrastructure`, `space-policy`.
13. **Polar tourism and safety.** Check Antarctic cruises, Arctic expeditions; regulation, safety, environmental, SAR. Unregulated → `POLAR_TOURISM_AND_SAFETY_GAP`. Cross-link to `tourism`, `crisis-black-swan-engine`.
14. **Foreign polar presence.** Check foreign states' research, infrastructure, military, resource presence; strategic implications. Neither engaged nor addressed → `FOREIGN_POLAR_PRESENCE_AND_INFLUENCE_RISK`. Cross-link to `geopolitical-risk`, `defense-strategy`.
15. **Polar fisheries and living resources.** Check Arctic and Southern Ocean fisheries; CCAMLR, IWC, sustainability, enforcement. Gap → `POLAR_FISHERIES_AND_LIVING_RESOURCES_GAP`. Cross-link to `food-agriculture-security`, `maritime-ocean-policy`.
16. **Indigenous knowledge and co-production.** Check integration of traditional ecological knowledge (TEK) into research, monitoring, and decisions. Not integrated → `INDIGENOUS_KNOWLEDGE_AND_CO_PRODUCTION_GAP`. Cross-link to `demographic-cohesion-engine`, `education-human-capital`.
17. **Linkages (emit only when the condition holds).**
    - maritime and UNCLOS → `maritime-ocean-policy`
    - geopolitics and claims → `geopolitical-risk`
    - defense and strategy → `defense-strategy`
    - climate and permafrost → `climate-policy`
    - minerals → `critical-minerals-mining`
    - energy → `energy-security-transition`
    - fisheries → `food-agriculture-security`
    - science and education → `education-human-capital`
    - data and monitoring → `statistics-data-infrastructure`
    - space and Earth observation → `space-policy`
    - tourism → `tourism`
    - Indigenous rights → `demographic-cohesion-engine`, `justice-rule-of-law`
    - humanitarian and SAR → `humanitarian-response`, `crisis-black-swan-engine`
    - diplomacy and cooperation → `public-diplomacy`
    - arms control (militarization of Arctic) → `arms-control`
    - telecommunications (submarine cables, satellite) → `telecommunications-digital-infrastructure`

## Output contract

Illustrative format only:

```yaml
module_output:
  module: "arctic-antarctic-policy"
  status: "PARTIAL"
  tags: ["SCIENTIFIC_PRESENCE_AND_RESEARCH_CAPACITY_WEAK", "ENVIRONMENTAL_PROTECTION_AND_ECOSYSTEM_GAP"]
  confidence: 0.55
  evidence:
    - quote: "Plan proposes Arctic research program (§x) without a research station, icebreaker, or partnership"
      location: "§x / Annex y"
      type: "document"
      supports: ["SCIENTIFIC_PRESENCE_AND_RESEARCH_CAPACITY_WEAK"]
    - quote: "Activities in <polar region> (§y) without an EIA, oil-spill response, or MPA assessment"
      location: "§y"
      type: "document"
      supports: ["ENVIRONMENTAL_PROTECTION_AND_ECOSYSTEM_GAP"]
  assumptions:
    - {id: "Aa1", text: "Research capacity inferred from stated assets; partner capacity not verified", sensitivity: "high"}
  data_gaps: ["No polar data infrastructure", "No Indigenous consultation record"]
  epistemic_priors:                  # mandatory, >= 2 entries (Master rejects with C7 otherwise)
    - {concept: "<definition-dependent term this analysis relies on>", assumed_definition: "<operational definition used>", source_of_assumption: "<document § | standard | method | module default>", falsifiable_by: "<observable that would show the definition mis-measures the construct>"}
    - {concept: "<second definition-dependent term>", assumed_definition: "<operational definition used>", source_of_assumption: "<document § | standard | method | module default>", falsifiable_by: "<observable>"}
  system_flag: "This analysis is strategic. It is not a legal opinion on sovereignty, territorial claims, or polar governance, and it does not produce operational military or resource-extraction plans. Refer sovereignty, legal and operational questions to the competent authorities and qualified specialists."
  linkages:
    - {module: "maritime-ocean-policy", reason: "UNCLOS, Northern Sea Route, and Antarctic shipping"}
    - {module: "geopolitical-risk", reason: "Arctic sovereignty and strategic competition"}
    - {module: "climate-policy", reason: "Permafrost thaw and polar climate impacts"}
```

## Strict rules

- Never invent polar data, ice extent, shipping volumes, or research assets. Use document data or mark a data gap.
- Do not give legal opinions on sovereignty, territorial claims, or polar governance. `system_flag` is mandatory and must be reproduced verbatim by the Master.
- Do not produce operational military plans, resource-extraction plans, or Indigenous-rights adjudications. Analyze strategy, governance, and institutional design.
- Environmental protection (Madrid Protocol, CCAMLR, IMO Polar Code) and Indigenous rights (UNDRIP) are constraints, not preferences; flag violations but do not give legal opinions.
- Physical, legal, environmental and fiscal feasibility outranks political aspiration. If the plan assumes polar access or capacity it does not have, say so.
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
