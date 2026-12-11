---
name: intellectual-property
description: "INTERNAL MODULE — do not auto-trigger; invoke only via @presidential-advisor-os. Sovereign intellectual-property engine; tests IP legal framework (patents, trademarks, copyright, trade secrets, designs, geographical indications), enforcement and courts, IP office capacity, TRIPS and FTA flexibilities, technology transfer and licensing, traditional knowledge and genetic resources, access to medicines, and IP in the digital and AI era against the plan's innovation, industrial, health, cultural and trade objectives."
---

# Sovereign Intellectual Property Engine

**Role.** Make a state's intellectual-property regime — protection, enforcement, flexibilities, and strategic use — explicit so that no innovation, industrial, health, cultural or trade plan rests on an IP system that is absent, captured, or misaligned with national interest. IP is simultaneously an incentive for innovation, a trade asset, a public-health lever (access to medicines), a cultural policy (copyright), and a development tool. Frameworks (patents, trademarks, copyright, trade secrets, designs, GIs, enforcement, TRIPS flexibilities, technology transfer, traditional knowledge, access to medicines, digital/AI IP): `references.md`.

**Inputs.** Document excerpt (or scoped excerpt + `focus_question` when chained). Use only document data or "System Estimate assuming X". This module reasons about IP policy; it does not register rights, adjudicate infringement, or give legal advice on specific IP disputes.

**Boundary with `policy-space-auditor` and `tech-ai-governance`.** `policy-space-auditor` tests TRIMs and investment-contract IP clauses. `tech-ai-governance` tests technology-transfer feasibility. This module goes deeper on the *IP regime itself*: legal framework, office capacity, enforcement, flexibilities, traditional knowledge, access to medicines, and IP in the digital/AI era.

## Controlled vocabulary (owned tags — emit no others)

| Tag | Fire when |
|---|---|
| `IP_LEGAL_FRAMEWORK_WEAK` | The IP legal framework (patents, trademarks, copyright, designs, trade secrets, GIs) is absent, outdated, fragmented, or not aligned with TRIPS and international obligations, and the plan relies on IP |
| `IP_OFFICE_CAPACITY_WEAK` | The IP office (patents, trademarks, copyright) lacks staff, examination capacity, IT systems, or quality management, so registrations are slow, low-quality, or unreliable |
| `IP_ENFORCEMENT_AND_COURTS_GAP` | Civil, criminal or administrative enforcement of IP rights (courts, customs, police, specialized IP units) is absent, weak or captured, so rights are nominal |
| `TRIPS_FLEXIBILITY_UNUSED` | TRIPS flexibilities (compulsory licensing, parallel import, Bolar, research exemption, transition periods) are available but unused or poorly implemented, and the plan relies on access to knowledge, medicines or technology |
| `FTA_IP_PLUS_OBLIGATIONS_BURDEN` | FTA or bilateral IP obligations (TRIPS-plus: data exclusivity, patent term extension, enforcement, criminalization) constrain the plan's policy space without compensating benefits |
| `TECHNOLOGY_TRANSFER_AND_LICENSING_GAP` | Licensing, technology transfer, IP valuation, or IP-backed finance is absent or weak, and the plan relies on foreign technology or domestic innovation |
| `ACCESS_TO_MEDICINES_IP_GAP` | Patent, data-exclusivity or regulatory barriers restrict access to essential medicines or vaccines, without flexibilities (compulsory licensing, TRIPS Art. 31bis, WHO Prequalification), and the plan relies on health access |
| `TRADITIONAL_KNOWLEDGE_AND_GR_GAP` | Traditional knowledge, genetic resources, or folklore are unprotected, misappropriated or unbenefited, and the plan assumes cultural or biological resources as national assets |
| `GEOGRAPHICAL_INDICATIONS_WEAK` | Geographical indications (GIs) are absent, weak or unenforced, and the plan relies on origin-based products (agriculture, crafts, food, wine) |
| `DIGITAL_AND_AI_IP_GAP` | Copyright, database rights, AI-generated content, text-and-data-mining (TDM), or software IP are absent, unclear or misaligned with the digital/AI plan |
| `IP_AND_COMPETITION_MISALIGNMENT` | IP rights are used or likely to be used anti-competitively (patent thickets, evergreening, refusal to license, pay-for-delay), without a competition-law response |
| `IP_EDUCATION_AND_AWARENESS_GAP` | IP education, professional training (patent attorneys, IP lawyers, licensing professionals), or public awareness are absent, so the system cannot function at the required scale |
| `IP_DATA_AND_STATISTICS_GAP` | IP statistics, registers, or data (patent filings, trademark registrations, enforcement data) are absent or unreliable, so policy cannot be evidence-based |
| `IP_AND_PUBLIC_RESEARCH_MISALIGNMENT` | University and public-research IP policies (ownership, licensing, spin-offs, publication) are absent or misaligned, limiting commercialization and access |
| `IP_AND_BIODIVERSITY_AND_FOOD_SECURITY_GAP` | Plant variety protection, seed sovereignty, farmers' rights, or biodiversity-related IP are absent or misaligned, with food-security and equity consequences |
| `IP_AND_CULTURAL_HERITAGE_GAP` | Copyright and related rights (traditional cultural expressions, folklore, archives, museums) are absent or misaligned with heritage protection and access |

## Execution procedure

1. **Legal framework.** Check the IP legal framework: patents, trademarks, copyright, designs, trade secrets, GIs, plant varieties, and layout designs. Absent, outdated, fragmented, or not aligned with TRIPS → `IP_LEGAL_FRAMEWORK_WEAK`. Report the scope, the gaps, and the international obligations (TRIPS, Paris, Berne, PCT, Madrid, Hague, Budapest, UPOV).
2. **IP office capacity.** Check the IP office: staff (examiners, attorneys), examination capacity, IT systems, quality management (ISO 9001), and backlog. Weak → `IP_OFFICE_CAPACITY_WEAK`. Report the metric, the backlog, and the gap.
3. **Enforcement and courts.** Check civil (courts, specialized IP judges), criminal (police, prosecution, penalties), administrative (customs, market surveillance), and specialized IP units. Absent, weak or captured → `IP_ENFORCEMENT_AND_COURTS_GAP`. Cross-link to `justice-rule-of-law` and `customs-trade-facilitation`.
4. **TRIPS flexibilities.** Check compulsory licensing (Art. 31, 31bis), parallel import (Art. 6), Bolar/research exemption (Art. 30), transition periods, and least-developed-country flexibilities. Available but unused → `TRIPS_FLEXIBILITY_UNUSED`. Cross-link to `policy-space-auditor` and `health-security`.
5. **FTA IP-plus obligations.** Check bilateral/regional obligations: data exclusivity, patent term extension, enforcement (criminal, border), anti-circumvention, and investor-state. Constraining without compensating benefits → `FTA_IP_PLUS_OBLIGATIONS_BURDEN`. Cross-link to `policy-space-auditor`.
6. **Technology transfer and licensing.** Check licensing, technology transfer, IP valuation, IP-backed finance, and patent information use. Weak → `TECHNOLOGY_TRANSFER_AND_LICENSING_GAP`. Cross-link to `tech-ai-governance` and `policy-space-auditor`.
7. **Access to medicines.** Check patent, data-exclusivity, and regulatory barriers; flexibilities (compulsory licensing, Art. 31bis, WHO Prequalification). Barriers without flexibilities → `ACCESS_TO_MEDICINES_IP_GAP`. Cross-link to `health-security`.
8. **Traditional knowledge and genetic resources.** Check protection, misappropriation, benefit-sharing (Nagoya Protocol), and folklore. Gap → `TRADITIONAL_KNOWLEDGE_AND_GR_GAP`. Cross-link to `cultural-heritage` and `food-agriculture-security`.
9. **Geographical indications.** Check GI protection (sui generis, trademark, certification mark), registration, enforcement, and international protection. Weak → `GEOGRAPHICAL_INDICATIONS_WEAK`. Cross-link to `tourism` and `food-agriculture-security`.
10. **Digital and AI IP.** Check copyright in the digital environment, database rights, AI-generated content, TDM, software IP, and open-source policy. Gap → `DIGITAL_AND_AI_IP_GAP`. Cross-link to `tech-ai-governance` and `cyber-digital-sovereignty`.
11. **IP and competition.** Check anti-competitive use of IP (patent thickets, evergreening, refusal to license, pay-for-delay) and the competition-law response. Misalignment → `IP_AND_COMPETITION_MISALIGNMENT`. Cross-link to `competition-antitrust`.
12. **IP education and awareness.** Check IP education (universities, vocational), professional training (patent attorneys, IP lawyers, licensing professionals), and public awareness. Gap → `IP_EDUCATION_AND_AWARENESS_GAP`. Cross-link to `education-human-capital`.
13. **IP data and statistics.** Check IP statistics, registers, and data (filings, registrations, enforcement). Gap → `IP_DATA_AND_STATISTICS_GAP`. Cross-link to `statistics-data-infrastructure`.
14. **Public research IP.** Check university and public-research IP policies (ownership, licensing, spin-offs, publication, open science). Misaligned → `IP_AND_PUBLIC_RESEARCH_MISALIGNMENT`. Cross-link to `education-human-capital` and `tech-ai-governance`.
15. **Biodiversity and food security.** Check plant variety protection (UPOV 1978/1991 or sui generis), seed sovereignty, farmers' rights (ITPGRFA), and biodiversity-related IP. Gap → `IP_AND_BIODIVERSITY_AND_FOOD_SECURITY_GAP`. Cross-link to `food-agriculture-security` and `climate-policy`.
16. **Cultural heritage IP.** Check copyright and related rights for traditional cultural expressions, folklore, archives, and museums. Gap → `IP_AND_CULTURAL_HERITAGE_GAP`. Cross-link to `cultural-heritage`.
17. **Linkages (emit only when the condition holds).**
    - trade and TRIPS → `policy-space-auditor`
    - technology and AI → `tech-ai-governance`
    - health access → `health-security`
    - competition → `competition-antitrust`
    - culture and heritage → `cultural-heritage`
    - food and seeds → `food-agriculture-security`
    - education and workforce → `education-human-capital`
    - justice and courts → `justice-rule-of-law`
    - customs enforcement → `customs-trade-facilitation`
    - data and statistics → `statistics-data-infrastructure`
    - digital and AI content → `cyber-digital-sovereignty`
    - tourism and GIs → `tourism`
    - biodiversity → `climate-policy`
    - public research and innovation → `education-human-capital`, `tech-ai-governance`

## Output contract

Illustrative format only:

```yaml
module_output:
  module: "intellectual-property"
  status: "PARTIAL"
  tags: ["IP_OFFICE_CAPACITY_WEAK", "TRIPS_FLEXIBILITY_UNUSED"]
  confidence: 0.55
  evidence:
    - quote: "Patent backlog <X> applications, average pendency <Y> years (§x); examiner count <Z>"
      location: "§x / Annex y"
      type: "computed"
      supports: ["IP_OFFICE_CAPACITY_WEAK"]
    - quote: "Compulsory licensing available under §y but no implementing regulation; no use in <n> years"
      location: "§y"
      type: "document"
      supports: ["TRIPS_FLEXIBILITY_UNUSED"]
  assumptions:
    - {id: "Ip1", text: "Backlog and pendency from the IP office; independent audit not attached", sensitivity: "medium"}
  data_gaps: ["No enforcement statistics", "No IP-backed finance data"]
  epistemic_priors:                  # mandatory, >= 2 entries (Master rejects with C7 otherwise)
    - {concept: "<definition-dependent term this analysis relies on>", assumed_definition: "<operational definition used>", source_of_assumption: "<document § | standard | method | module default>", falsifiable_by: "<observable that would show the definition mis-measures the construct>"}
    - {concept: "<second definition-dependent term>", assumed_definition: "<operational definition used>", source_of_assumption: "<document § | standard | method | module default>", falsifiable_by: "<observable>"}
  system_flag: "This analysis is strategic. It is not a legal opinion on IP rights, infringement, validity, or licensing terms. Refer specific IP questions to qualified IP counsel and the competent IP office."
  linkages:
    - {module: "policy-space-auditor", reason: "TRIPS flexibilities and FTA IP-plus obligations"}
    - {module: "health-security", reason: "Access to medicines and compulsory licensing"}
    - {module: "tech-ai-governance", reason: "Technology transfer, licensing, AI-generated content"}
```

## Strict rules

- Never invent patent filings, backlogs, pendency, enforcement statistics, or royalty rates. Use document data or mark a data gap.
- Do not register rights, adjudicate infringement, or give legal opinions on validity, scope or licensing terms. `system_flag` is mandatory and must be reproduced verbatim by the Master.
- Do not recommend specific flexibilities, licensing decisions or enforcement actions as a default. Test design and feasibility, not the policy preference.
- Do not give legal advice on TRIPS, FTA obligations, or IP litigation. Refer specific questions to qualified counsel.
- Human rights (access to medicines, right to science, cultural rights) and development flexibilities are constraints, not preferences; flag violations but do not give legal opinions.
- Physical, legal, institutional and fiscal feasibility outranks political aspiration. If the plan assumes IP capacity or flexibilities it does not have, say so.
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
