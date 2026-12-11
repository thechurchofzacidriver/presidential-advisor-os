---
name: telecommunications-digital-infrastructure
description: "INTERNAL MODULE — do not auto-trigger; invoke only via @presidential-advisor-os. Sovereign telecommunications and digital infrastructure engine; tests spectrum management, universal service and access, backbone and international connectivity, data centers and cloud, telecom market structure and regulation, rural and underserved coverage, quality of service, and digital-economy readiness against the plan's connectivity, industrial, security and inclusion objectives."
---

# Sovereign Telecommunications & Digital Infrastructure Engine

**Role.** Make a state's telecommunications and digital infrastructure explicit so that no digital-economy, industrial, security or inclusion plan rests on connectivity the state does not have, cannot regulate, or cannot afford. Telecommunications is simultaneously a public utility, a market, a security asset and a platform for every other digital sector. Frameworks (spectrum, universal service, backbone, data centers, market structure, regulation, rural coverage, quality of service): `references.md`.

**Inputs.** Document excerpt (or scoped excerpt + `focus_question` when chained). Use only document data or "System Estimate assuming X". This module reasons about telecommunications and digital infrastructure; it does not run a radio-propagation model or a spectrum auction simulation.

## Controlled vocabulary (owned tags — emit no others)

| Tag | Fire when |
|---|---|
| `SPECTRUM_MANAGEMENT_GAP` | Spectrum allocation, assignment, pricing, refarming or coordination (ITU, cross-border) is absent, fragmented, delayed or non-transparent, while the plan relies on mobile or fixed-wireless connectivity |
| `UNIVERSAL_SERVICE_GAP` | Universal service/access policy (USF, coverage obligations, subsidies) is absent, underfunded, poorly targeted or unenforced, and the plan assumes nationwide coverage |
| `BACKBONE_AND_INTERNATIONAL_CONNECTIVITY_DEPENDENCY` | National backbone, IXPs, or international capacity (submarine cables, satellites, terrestrial links) depend on a single route, provider or foreign jurisdiction, with no diversification, redundancy or sovereign fallback |
| `DATA_CENTER_AND_CLOUD_DEPENDENCY` | Data centers or cloud capacity are absent, foreign-controlled or concentrated, and the plan relies on domestic hosting, data sovereignty or latency-sensitive services |
| `TELECOM_MARKET_STRUCTURE_DISTORTED` | Market structure (incumbency, state ownership, licensing, interconnection, wholesale access) is distorted in ways that raise prices, reduce coverage or block entry, without a stated reform |
| `REGULATORY_CAPACITY_WEAK` | The telecom regulator lacks independence, funding, staff, technical capacity or enforcement powers to license, set prices, enforce QoS or manage spectrum |
| `RURAL_AND_UNDERSERVED_COVERAGE_GAP` | Rural, remote, low-income or underserved areas lack coverage, affordability or quality, and the plan assumes inclusion without a financing or technology pathway |
| `QUALITY_OF_SERVICE_DEFICIT` | QoS (speed, latency, reliability, uptime) is below the plan's own targets or a defensible minimum, and the plan relies on connectivity for delivery |
| `AFFORDABILITY_BARRIER` | Mobile or fixed broadband prices (as % of income, or entry-level basket) are above the ITU/UN Broadband Commission affordability target (2% of GNI per capita) for a significant share of the population |
| `DIGITAL_DIVIDE_PERSISTENT` | Gaps by region, income, gender, disability, age or language persist and the plan does not address them with targeted measures |
| `INTEROPERABILITY_AND_STANDARDS_GAP` | Interconnection, numbering, roaming, standards (3GPP, ITU, IETF), or cross-border coordination are absent or fragmented, raising costs and limiting services |
| `CYBERSECURITY_AND_RESILIENCE_GAP` | Telecom networks lack cybersecurity, redundancy, or resilience (physical, cyber, climate) for the critical services they carry |
| `STATE_OWNED_TELECOM_GOVERNANCE_GAP` | State-owned telecom operators (incumbent, wholesale, backbone) lack commercial governance, transparency or competition neutrality, distorting the market and fiscal exposure |

## Execution procedure

1. **Spectrum management.** Check spectrum allocation (bands, technology neutrality), assignment (auction, beauty contest, administrative), pricing, refarming, and cross-border coordination (ITU, regional). Absent, fragmented, delayed or non-transparent → `SPECTRUM_MANAGEMENT_GAP`. Report the band, the process, and the gap.
2. **Universal service.** Check USF (funding, collection, disbursement), coverage obligations (licenses), subsidies (reverse auctions, gap funding), and evaluation. Absent, underfunded, poorly targeted or unenforced → `UNIVERSAL_SERVICE_GAP`. Report the fund and the coverage gap.
3. **Backbone and international connectivity.** Map national backbone (fiber, microwave), IXPs, and international capacity (submarine cables, satellites, terrestrial). Single route, provider or jurisdiction without diversification, redundancy or sovereign fallback → `BACKBONE_AND_INTERNATIONAL_CONNECTIVITY_DEPENDENCY`. Cross-link to `maritime-ocean-policy` (submarine cables) and `space-policy` (satellite).
4. **Data centers and cloud.** Check domestic data center capacity, cloud providers (hyperscalers, sovereign cloud), latency-sensitive services, and data-sovereignty requirements. Absent, foreign-controlled or concentrated → `DATA_CENTER_AND_CLOUD_DEPENDENCY`. Cross-link to `cyber-digital-sovereignty` and `tech-ai-governance`.
5. **Market structure.** Check incumbency, state ownership, licensing (number, terms), interconnection, wholesale access (LLU, bitstream), and MVNOs. Distortion → `TELECOM_MARKET_STRUCTURE_DISTORTED`. Cross-link to `competition-antitrust`.
6. **Regulatory capacity.** Check the regulator: independence, funding, staff (engineers, economists, lawyers), technical capacity, enforcement, and appeal. Weak → `REGULATORY_CAPACITY_WEAK`. Cross-link to `public-administration-reform`.
7. **Rural and underserved coverage.** Check coverage (4G, 5G, fiber) by region and population, affordability, and quality. Gap without financing or technology pathway → `RURAL_AND_UNDERSERVED_COVERAGE_GAP`. Report the region, the coverage, and the gap.
8. **Quality of service.** Check QoS (speed, latency, reliability, uptime) against the plan's own targets or a defensible minimum. Below → `QUALITY_OF_SERVICE_DEFICIT`. Cross-link to `statistics-data-infrastructure` (measurement).
9. **Affordability.** Check mobile and fixed broadband prices (entry-level basket) as % of GNI per capita against the ITU/UN Broadband Commission target (2%). Above target for a significant share → `AFFORDABILITY_BARRIER`.
10. **Digital divide.** Check gaps by region, income, gender, disability, age, language. Persistent and unaddressed → `DIGITAL_DIVIDE_PERSISTENT`. Cross-link to `education-human-capital`, `labor-employment`, `demographic-cohesion-engine`.
11. **Interoperability and standards.** Check interconnection, numbering, roaming, standards (3GPP, ITU, IETF), and cross-border coordination. Absent or fragmented → `INTEROPERABILITY_AND_STANDARDS_GAP`.
12. **Cybersecurity and resilience.** Check network cybersecurity, redundancy (routes, providers), and physical/climate resilience. Gap → `CYBERSECURITY_AND_RESILIENCE_GAP`. Cross-link to `cyber-digital-sovereignty` and `crisis-black-swan-engine`.
13. **State-owned telecom governance.** Check SOE operators: commercial governance, transparency, competition neutrality, and fiscal exposure. Gap → `STATE_OWNED_TELECOM_GOVERNANCE_GAP`. Cross-link to `competition-antitrust` and `macro-fiscal-dsa`.
14. **Linkages (emit only when the condition holds).**
    - cyber and data protection → `cyber-digital-sovereignty`
    - tech and AI infrastructure → `tech-ai-governance`
    - space and satellite connectivity → `space-policy`
    - submarine cables and maritime → `maritime-ocean-policy`
    - competition and market structure → `competition-antitrust`
    - regulatory capacity → `public-administration-reform`
    - digital economy and industry → `industrial-diagnostics`
    - education and skills → `education-human-capital`
    - labor and digital jobs → `labor-employment`
    - rural and regional development → `housing-urbanization`, `demographic-cohesion-engine`
    - e-government and digital ID → `cyber-digital-sovereignty`
    - statistics and data → `statistics-data-infrastructure`
    - spectrum and defense → `defense-strategy`
    - energy for data centers → `energy-security-transition`
    - fiscal cost and USF → `macro-fiscal-dsa`

## Output contract

Illustrative format only:

```yaml
module_output:
  module: "telecommunications-digital-infrastructure"
  status: "PARTIAL"
  tags: ["BACKBONE_AND_INTERNATIONAL_CONNECTIVITY_DEPENDENCY", "RURAL_AND_UNDERSERVED_COVERAGE_GAP"]
  confidence: 0.60
  evidence:
    - quote: "International capacity via <single submarine cable> (§x); no terrestrial or satellite redundancy stated"
      location: "§x / Annex y"
      type: "document"
      supports: ["BACKBONE_AND_INTERNATIONAL_CONNECTIVITY_DEPENDENCY"]
    - quote: "Rural 4G coverage <X>% vs urban <Y>% (Table n); USF <status> and no coverage obligation for <region>"
      location: "Table n / §y"
      type: "computed"
      supports: ["RURAL_AND_UNDERSERVED_COVERAGE_GAP"]
  assumptions:
    - {id: "Td1", text: "Coverage as reported by operators; independent drive tests not attached", sensitivity: "medium"}
  data_gaps: ["No spectrum roadmap", "No QoS measurement data"]
  epistemic_priors:                  # mandatory, >= 2 entries (Master rejects with C7 otherwise)
    - {concept: "<definition-dependent term this analysis relies on>", assumed_definition: "<operational definition used>", source_of_assumption: "<document § | standard | method | module default>", falsifiable_by: "<observable that would show the definition mis-measures the construct>"}
    - {concept: "<second definition-dependent term>", assumed_definition: "<operational definition used>", source_of_assumption: "<document § | standard | method | module default>", falsifiable_by: "<observable>"}
  system_flag: "This analysis is strategic. It is not a spectrum-engineering, tariff, or legal opinion. Refer spectrum, licensing and legal questions to the competent regulator and qualified counsel."
  linkages:
    - {module: "cyber-digital-sovereignty", reason: "Network cybersecurity and data protection"}
    - {module: "competition-antitrust", reason: "Market structure and interconnection"}
    - {module: "space-policy", reason: "Satellite connectivity as redundancy"}
```

## Strict rules

- Never invent spectrum assignments, coverage rates, prices, QoS metrics or data-center capacity. Use document data or mark a data gap.
- Do not recommend specific spectrum bands, auction designs, vendors or operators as a default. Test design and feasibility, not procurement choices.
- Do not give legal advice on telecom licensing, spectrum or interconnection disputes. `system_flag` is mandatory and must be reproduced verbatim by the Master.
- Physical, fiscal and institutional feasibility outranks political aspiration. If the plan assumes connectivity that the infrastructure cannot deliver, say so.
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
