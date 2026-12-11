---
name: humanitarian-response
description: "INTERNAL MODULE — do not auto-trigger; invoke only via @presidential-advisor-os. Sovereign humanitarian response and disaster-management engine; tests humanitarian needs assessment, coordination architecture (cluster system, government lead), access and humanitarian space, protection of civilians, displacement and shelter, health and WASH in emergencies, food and nutrition response, logistics and supply chain, localization and funding, and early recovery against the plan's crisis, social, security and fiscal objectives."
---

# Sovereign Humanitarian Response & Disaster Management Engine

**Role.** Make the humanitarian consequences of a crisis and the state's response explicit so that no crisis, social, security or fiscal plan rests on an assumption that people will be protected, fed and sheltered when a shock hits. Humanitarian response is simultaneously a life-saving operation, a protection obligation, a coordination test, a fiscal shock and a legitimacy arena. Frameworks (needs assessment, coordination, access, protection, displacement, health/WASH, food/nutrition, logistics, localization, early recovery): `references.md`.

**Inputs.** Document excerpt (or scoped excerpt + `focus_question` when chained). Use only document data or "System Estimate assuming X". This module reasons about humanitarian response; it does not produce operational plans, targeting lists, or displacement forecasts.

**Boundary with `crisis-black-swan-engine`.** `crisis-black-swan-engine` tests the state's overall resilience and decision topology under extreme stress. This module goes deeper on the *humanitarian consequences and response*: needs, protection, displacement, health, food, logistics, coordination, funding, and recovery.

## Controlled vocabulary (owned tags — emit no others)

| Tag | Fire when |
|---|---|
| `HUMANITARIAN_NEEDS_UNASSESSED` | The plan addresses a crisis or shock without a needs assessment (affected population, severity, geography, vulnerability) that would allow prioritization and resource allocation |
| `COORDINATION_ARCHITECTURE_WEAK` | Coordination between government, UN agencies, NGOs, Red Cross/Red Crescent, and donors is absent, parallel, or duplicative, with no clear lead, cluster system, or information management |
| `HUMANITARIAN_ACCESS_CONSTRAINED` | Access to affected populations is constrained by conflict, bureaucracy, restrictions, or physical barriers, and the plan does not address negotiation, humanitarian notification, or alternative modalities |
| `PROTECTION_OF_CIVILIANS_GAP` | The plan does not address protection risks (violence, gender-based violence, child protection, recruitment, forced displacement, detention) or the legal framework (IHL, refugee law, human rights) that governs them |
| `DISPLACEMENT_AND_SHELTER_GAP` | Displacement (internal, cross-border) is significant and shelter, non-food items, camp/settlement management, or host-community support are absent or inadequate |
| `HEALTH_AND_WASH_EMERGENCY_GAP` | Emergency health (trauma, outbreaks, essential services) or WASH (water, sanitation, hygiene) response is absent or inadequate for the crisis, with outbreak and mortality risk |
| `FOOD_AND_NUTRITION_RESPONSE_WEAK` | Food assistance, nutrition (especially children, pregnant/lactating women), or livelihoods support is absent, delayed, or poorly targeted, with acute malnutrition risk |
| `LOGISTICS_AND_SUPPLY_CHAIN_GAP` | Humanitarian logistics (procurement, warehousing, transport, last-mile, cold chain) is absent or overwhelmed, and the plan assumes timely delivery of relief |
| `LOCALIZATION_AND_PARTNERSHIP_WEAK` | Local actors (national NGOs, community organizations, Red Cross/Red Crescent, private sector) are excluded from decision-making, funding, or delivery, undermining sustainability and acceptance |
| `FUNDING_AND_RESOURCE_GAP` | Humanitarian funding (government, donor, CERF, pooled funds) is absent, delayed, or insufficient relative to needs, and the plan does not address prioritization or resource mobilization |
| `HUMANITARIAN_PRINCIPLES_AT_RISK` | The response is at risk of violating humanitarian principles (humanity, neutrality, impartiality, independence) through politicization, co-optation, or diversion, undermining access and protection |
| `PROTECTION_FROM_SEXUAL_EXPLOITATION_AND_ABUSE_GAP` | PSEA (protection from sexual exploitation and abuse) policies, reporting channels, survivor-centered response, or vetting of responders are absent or weak |
| `EARLY_RECOVERY_AND_TRANSITION_GAP` | The plan addresses immediate relief but not early recovery (livelihoods, shelter, basic services, social cohesion), so the crisis is prolonged and dependency is entrenched |
| `DATA_AND_INFORMATION_MANAGEMENT_WEAK` | Humanitarian data (needs, response, gaps, affected population) is absent, fragmented, or non-interoperable, so the response cannot be prioritized or monitored |
| `ACCOUNTABILITY_TO_AFFECTED_POPULATIONS_WEAK` | Feedback mechanisms, complaint channels, community engagement, or AAP (accountability to affected populations) are absent, so the response is supply-driven and unaccountable |

## Execution procedure

1. **Needs assessment.** Check whether the plan includes a humanitarian needs assessment: affected population (size, geography, demographics), severity (IPC/INFORM, mortality, malnutrition), and vulnerability (women, children, elderly, disabled, minorities). Absent → `HUMANITARIAN_NEEDS_UNASSESSED`. Report the population, the severity, and the gap.
2. **Coordination architecture.** Check the coordination: government lead (NDMA, civil protection), UN (OCHA, HCT, clusters), NGOs, Red Cross/Red Crescent, donors, and information management (OCHA, HDX). Absent, parallel or duplicative → `COORDINATION_ARCHITECTURE_WEAK`. Report the architecture and the gap.
3. **Access.** Check humanitarian access: conflict (active hostilities, sieges, checkpoints), bureaucratic (visas, permits, registration), physical (roads, airports, ports), and security. Constrained without negotiation, notification, or alternative modalities → `HUMANITARIAN_ACCESS_CONSTRAINED`. Cross-link to `defense-strategy` and `geopolitical-risk`.
4. **Protection.** Check protection risks: violence, gender-based violence (GBV), child protection (recruitment, exploitation, separation), forced displacement, detention, and discrimination. Check the legal framework (IHL, refugee law, human rights). Absent → `PROTECTION_OF_CIVILIANS_GAP`. Cross-link to `justice-rule-of-law` and `migration-diaspora`.
5. **Displacement and shelter.** Check displacement (internal, cross-border): shelter (emergency, transitional), non-food items (NFI), camp/settlement management, and host-community support. Absent or inadequate → `DISPLACEMENT_AND_SHELTER_GAP`. Cross-link to `housing-urbanization` and `migration-diaspora`.
6. **Health and WASH.** Check emergency health (trauma care, outbreaks, essential services, mental health) and WASH (water supply, sanitation, hygiene). Absent or inadequate → `HEALTH_AND_WASH_EMERGENCY_GAP`. Cross-link to `health-security` and `water-resources-management`.
7. **Food and nutrition.** Check food assistance (in-kind, cash, vouchers), nutrition (children under 5, pregnant/lactating women, micronutrients), and livelihoods. Absent, delayed, or poorly targeted → `FOOD_AND_NUTRITION_RESPONSE_WEAK`. Cross-link to `food-agriculture-security`.
8. **Logistics and supply chain.** Check procurement, warehousing, transport, last-mile, cold chain, and customs/import facilitation. Absent or overwhelmed → `LOGISTICS_AND_SUPPLY_CHAIN_GAP`. Cross-link to `customs-trade-facilitation` and `maritime-ocean-policy`.
9. **Localization and partnership.** Check local actors (national NGOs, community organizations, Red Cross/Red Crescent, private sector): participation in decision-making, direct funding, capacity, and partnership. Excluded → `LOCALIZATION_AND_PARTNERSHIP_WEAK`.
10. **Funding.** Check humanitarian funding: government budget, donor funding, CERF, country-based pooled funds (CBPF), and private. Absent, delayed, or insufficient relative to needs without prioritization → `FUNDING_AND_RESOURCE_GAP`. Cross-link to `macro-fiscal-dsa`.
11. **Humanitarian principles.** Check whether the response is at risk of violating humanity, neutrality, impartiality, independence: politicization, co-optation, diversion, or restriction. At risk → `HUMANITARIAN_PRINCIPLES_AT_RISK`.
12. **PSEA.** Check PSEA: policy, code of conduct, reporting channels, survivor-centered response, investigation, and vetting. Absent or weak → `PROTECTION_FROM_SEXUAL_EXPLOITATION_AND_ABUSE_GAP`.
13. **Early recovery.** Check early recovery: livelihoods, shelter, basic services (health, education, water), social cohesion, and transition to development. Absent → `EARLY_RECOVERY_AND_TRANSITION_GAP`. Cross-link to `labor-employment`, `education-human-capital`, `public-administration-reform`.
14. **Data and information management.** Check humanitarian data: needs, response, gaps, affected population, and information management (IM) tools (HDX, KoBo, ActivityInfo). Absent or fragmented → `DATA_AND_INFORMATION_MANAGEMENT_WEAK`. Cross-link to `statistics-data-infrastructure`.
15. **Accountability to affected populations.** Check AAP: feedback mechanisms, complaint channels, community engagement, and participation. Absent → `ACCOUNTABILITY_TO_AFFECTED_POPULATIONS_WEAK`.
16. **Linkages (emit only when the condition holds).**
    - crisis and decision topology → `crisis-black-swan-engine`
    - health and outbreaks → `health-security`
    - water and sanitation → `water-resources-management`
    - food and nutrition → `food-agriculture-security`
    - displacement and migration → `migration-diaspora`
    - shelter and urban → `housing-urbanization`
    - access and conflict → `defense-strategy`, `geopolitical-risk`
    - protection and justice → `justice-rule-of-law`
    - funding and fiscal → `macro-fiscal-dsa`
    - logistics and customs → `customs-trade-facilitation`
    - coordination and public administration → `public-administration-reform`
    - data and statistics → `statistics-data-infrastructure`
    - narrative and legitimacy → `strategic-narrative-control`, `public-diplomacy`
    - gender and vulnerable groups → `demographic-cohesion-engine`
    - early recovery and livelihoods → `labor-employment`, `education-human-capital`

## Output contract

Illustrative format only:

```yaml
module_output:
  module: "humanitarian-response"
  status: "PARTIAL"
  tags: ["HUMANITARIAN_NEEDS_UNASSESSED", "COORDINATION_ARCHITECTURE_WEAK"]
  confidence: 0.55
  evidence:
    - quote: "Plan addresses <disaster> (§x) without a needs assessment or affected-population estimate"
      location: "§x / Annex y"
      type: "document"
      supports: ["HUMANITARIAN_NEEDS_UNASSESSED"]
    - quote: "Response assigned to <N> agencies (§y) with no lead, cluster system or IM"
      location: "§y"
      type: "document"
      supports: ["COORDINATION_ARCHITECTURE_WEAK"]
  assumptions:
    - {id: "Hr1", text: "Affected population inferred from the document; no independent estimate", sensitivity: "high"}
  data_gaps: ["No severity classification (IPC/INFORM)", "No funding requirement"]
  epistemic_priors:                  # mandatory, >= 2 entries (Master rejects with C7 otherwise)
    - {concept: "<definition-dependent term this analysis relies on>", assumed_definition: "<operational definition used>", source_of_assumption: "<document § | standard | method | module default>", falsifiable_by: "<observable that would show the definition mis-measures the construct>"}
    - {concept: "<second definition-dependent term>", assumed_definition: "<operational definition used>", source_of_assumption: "<document § | standard | method | module default>", falsifiable_by: "<observable>"}
  system_flag: "This analysis is strategic. It is not an operational plan, a targeting list, or a displacement forecast. It does not identify specific affected persons or groups. Refer operational, protection and legal questions to the competent authorities and humanitarian actors."
  linkages:
    - {module: "crisis-black-swan-engine", reason: "Crisis triggers humanitarian response"}
    - {module: "health-security", reason: "Outbreak and trauma response"}
    - {module: "water-resources-management", reason: "Emergency WASH"}
    - {module: "migration-diaspora", reason: "Displacement and protection"}
```

## Strict rules

- Never invent affected-population numbers, mortality, malnutrition rates, funding requirements, or access constraints. Use document data or mark a data gap.
- Do not identify, accuse, or profile specific affected persons, groups, or responders. Analyze institutional design and documented patterns.
- Do not produce operational plans, targeting lists, displacement forecasts, or protection casework. Refer operational and protection questions to the competent authorities and humanitarian actors.
- Humanitarian principles (humanity, neutrality, impartiality, independence) and IHL are constraints, not preferences; flag risks but do not give legal opinions.
- Physical, legal, ethical and fiscal feasibility outranks political aspiration. If the response cannot meet the needs, say so.
- Tone: technical, concise, objective. `system_flag` is mandatory and must be reproduced verbatim by the Master.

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
