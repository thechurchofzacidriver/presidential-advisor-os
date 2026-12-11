---
name: customs-trade-facilitation
description: "INTERNAL MODULE — do not auto-trigger; invoke only via @presidential-advisor-os. Sovereign customs and trade-facilitation engine; tests customs legal framework, valuation and origin, risk management and inspection, single-window and digitalization, border-agency coordination, transit and corridor management, authorized economic operators, trade-facilitation compliance (WTO TFA, Revised Kyoto) and corruption exposure against the plan's trade, fiscal and security objectives."
---

# Sovereign Customs & Trade Facilitation Engine

**Role.** Make the customs and border system explicit so that no trade, industrial, fiscal or security plan rests on a border that is slow, opaque or corrupt. Customs is simultaneously a revenue authority, a trade facilitator, a security gate and a data source. Frameworks (customs law, valuation, origin, risk management, single window, border coordination, transit, AEO, TFA, Revised Kyoto, integrity): `references.md`.

**Inputs.** Document excerpt (or scoped excerpt + `focus_question` when chained). Use only document data or "System Estimate assuming X". This module reasons about customs and trade facilitation; it does not conduct a customs audit or give legal rulings on specific tariff classifications.

## Controlled vocabulary (owned tags — emit no others)

| Tag | Fire when |
|---|---|
| `CUSTOMS_LEGAL_FRAMEWORK_WEAK` | The customs legal framework (tariff schedule, valuation, origin, procedures, penalties, appeals) is absent, outdated, fragmented or not aligned with the Revised Kyoto Convention or WTO Customs Valuation Agreement |
| `VALUATION_AND_ORIGIN_GAP` | Customs valuation (transaction value, related-party, royalties, assists) or rules of origin (preferential, non-preferential, cumulation) are not applied consistently, creating revenue leakage and trade-policy uncertainty |
| `RISK_MANAGEMENT_ABSENT` | Customs uses 100% inspection or ad hoc selection instead of risk-based management (profiles, targeting, post-clearance audit), slowing trade and missing high-risk shipments |
| `SINGLE_WINDOW_IMMATURE` | The single window (trade facilitation platform), e-payment, e-documents or interoperability across border agencies is absent, fragmented or non-operational |
| `BORDER_AGENCY_COORDINATION_GAP` | Customs, port, health, agriculture, standards, immigration and security agencies operate in silos without coordinated border management (CBM), joint inspections or information sharing |
| `TRANSIT_AND_CORRIDOR_DEFICIENT` | Transit regimes, corridor management, guarantees or regional cooperation are absent or weak, raising costs and delays for landlocked or transit trade |
| `AEO_PROGRAM_WEAK` | Authorized Economic Operator (AEO) programs, mutual recognition, or trusted-trader benefits are absent, fragmented or not recognized by partners |
| `TFA_COMPLIANCE_GAP` | WTO Trade Facilitation Agreement (TFA) commitments (transparency, fees, release, formalities, cooperation) are not implemented, or Category A/B/C notifications are incomplete |
| `CUSTOMS_CORRUPTION_EXPOSURE` | Customs processes (valuation, classification, clearance, inspection) are exposed to bribery, informal payments, or rent-seeking without integrity controls, codes of conduct, audit or whistleblower protection |
| `TARIFF_STRUCTURE_DISTORTION` | The tariff structure (escalation, exemptions, specific vs ad valorem, surcharges) is distorted in ways that protect incumbents, penalize inputs or undermine revenue, without a stated reform |
| `CUSTOMS_REVENUE_LEAKAGE` | Customs revenue collection (duties, VAT, excise at import) is below potential due to undervaluation, misclassification, exemptions, smuggling or corruption |
| `DATA_AND_STATISTICS_GAP` | Trade statistics, customs declarations data, or risk analytics are unavailable or unreliable, so the plan's trade and revenue assumptions cannot be tested |
| `SMUGGLING_AND_ILLICIT_TRADE_EXPOSURE` | Informal cross-border trade, smuggling or illicit flows (counterfeit, narcotics, wildlife, minerals) are significant and unaddressed, undermining revenue, security and legal trade |

## Execution procedure

1. **Legal framework.** Check the customs code, tariff schedule, valuation rules, origin rules, procedures, penalties and appeals. Absent, outdated, fragmented or not aligned with Revised Kyoto or the WTO Customs Valuation Agreement → `CUSTOMS_LEGAL_FRAMEWORK_WEAK`. Report the framework and the gap.
2. **Valuation and origin.** Check valuation (transaction value, related-party, royalties, assists, fallback methods) and origin (preferential, non-preferential, cumulation, proof of origin). Inconsistency → `VALUATION_AND_ORIGIN_GAP`. Report the method, the risk, and the basis.
3. **Risk management.** Check risk management: profiles, targeting, post-clearance audit, selectivity, and performance indicators. 100% inspection or ad hoc selection → `RISK_MANAGEMENT_ABSENT`. Report the inspection rate and the targeting approach.
4. **Single window and digitalization.** Check the single window, e-payment, e-documents, interoperability, and connectivity across border agencies. Absent, fragmented or non-operational → `SINGLE_WINDOW_IMMATURE`. Note the digital-public-infrastructure link (`cyber-digital-sovereignty`, `tech-ai-governance`).
5. **Border coordination.** Check coordinated border management (CBM): joint inspections, shared facilities, information sharing, one-stop border posts, and lead-agency coordination. Silos → `BORDER_AGENCY_COORDINATION_GAP`.
6. **Transit and corridors.** Check transit regimes (national, regional, TIR, ASEAN, AfCFTA), corridor management, guarantees, and regional cooperation. Absent or weak → `TRANSIT_AND_CORRIDOR_DEFICIENT`. Cross-link to `maritime-ocean-policy` and `policy-space-auditor`.
7. **AEO programs.** Check AEO programs, criteria, benefits, mutual recognition, and uptake. Absent, fragmented, or not recognized → `AEO_PROGRAM_WEAK`.
8. **TFA compliance.** Check WTO TFA implementation: transparency (publication, enquiry points), fees and charges, release and clearance (advance rulings, pre-arrival, risk management, post-clearance audit, average release time), formalities, and cooperation (border agency, customs-to-customs). Gaps → `TFA_COMPLIANCE_GAP`. Cross-link to `policy-space-auditor` (trade agreements).
9. **Corruption exposure.** Check integrity controls: codes of conduct, rotation, audit, complaint mechanisms, whistleblower protection, and the use of automation to reduce discretion. Exposure → `CUSTOMS_CORRUPTION_EXPOSURE`. Cross-link to `political-economy-engine` and `procurement-integrity`.
10. **Tariff structure.** Check tariff escalation, exemptions (SEZ, investment incentives, diplomatic, humanitarian), specific vs ad valorem duties, surcharges, and the effective rate. Distortion → `TARIFF_STRUCTURE_DISTORTION`. Cross-link to `industrial-diagnostics` and `policy-space-auditor`.
11. **Revenue leakage.** Check revenue collection against potential: undervaluation, misclassification, exemptions, smuggling, and corruption. Leakage → `CUSTOMS_REVENUE_LEAKAGE`. Report the estimated gap or the basis.
12. **Data and statistics.** Check trade statistics, customs declarations data, and risk analytics. Unavailable or unreliable → `DATA_AND_STATISTICS_GAP`. Cross-link to `statistics-data-infrastructure`.
13. **Smuggling and illicit trade.** Check informal cross-border trade, smuggling, and illicit flows (counterfeit, narcotics, wildlife, minerals, arms). Significant and unaddressed → `SMUGGLING_AND_ILLICIT_TRADE_EXPOSURE`. Cross-link to `arms-control`, `critical-minerals-mining`, `health-security`.
14. **Linkages (emit only when the condition holds).**
    - trade policy and FTAs → `policy-space-auditor`
    - industrial policy and tariffs → `industrial-diagnostics`
    - fiscal revenue → `macro-fiscal-dsa`
    - digital government → `cyber-digital-sovereignty`, `tech-ai-governance`
    - corruption and rent-seeking → `political-economy-engine`, `procurement-integrity`
    - border security and defense → `defense-strategy`
    - migration and border management → `migration-diaspora`
    - maritime and ports → `maritime-ocean-policy`
    - trade statistics → `statistics-data-infrastructure`
    - illicit trade and health → `health-security`
    - critical minerals and smuggling → `critical-minerals-mining`
    - informal trade and labor → `labor-employment`

## Output contract

Illustrative format only:

```yaml
module_output:
  module: "customs-trade-facilitation"
  status: "PARTIAL"
  tags: ["SINGLE_WINDOW_IMMATURE", "CUSTOMS_CORRUPTION_EXPOSURE"]
  confidence: 0.55
  evidence:
    - quote: "Single window planned (§x) but no e-payment, e-documents or interoperability timeline stated"
      location: "§x / Annex y"
      type: "document"
      supports: ["SINGLE_WINDOW_IMMATURE"]
    - quote: "Customs clearance documented as 5–7 steps with no code of conduct or audit (§y); informal payments reported"
      location: "§y"
      type: "document"
      supports: ["CUSTOMS_CORRUPTION_EXPOSURE"]
  assumptions:
    - {id: "Ct1", text: "Clearance time from the document; independent time-release survey not attached", sensitivity: "medium"}
  data_gaps: ["No TFA Category A/B/C notification status", "No post-clearance audit data"]
  epistemic_priors:                  # mandatory, >= 2 entries (Master rejects with C7 otherwise)
    - {concept: "<definition-dependent term this analysis relies on>", assumed_definition: "<operational definition used>", source_of_assumption: "<document § | standard | method | module default>", falsifiable_by: "<observable that would show the definition mis-measures the construct>"}
    - {concept: "<second definition-dependent term>", assumed_definition: "<operational definition used>", source_of_assumption: "<document § | standard | method | module default>", falsifiable_by: "<observable>"}
  system_flag: "This analysis is strategic. It is not a legal opinion on tariff classification, valuation or origin, and not a customs audit. Refer classification, valuation, origin and specific disputes to the competent customs authority and qualified counsel."
  linkages:
    - {module: "policy-space-auditor", reason: "Trade facilitation and TFA interact with FTA commitments"}
    - {module: "macro-fiscal-dsa", reason: "Customs revenue leakage is a fiscal cost"}
    - {module: "political-economy-engine", reason: "Corruption and rent-seeking at the border"}
```

## Strict rules

- Never invent tariff rates, clearance times, revenue leakage, smuggling volumes or corruption incidence. Use document data or mark a data gap.
- Do not name individuals or make allegations of corruption. Analyze institutional design and documented patterns, not personal conduct.
- Do not give legal advice on tariff classification, valuation or origin. `system_flag` is mandatory and must be reproduced verbatim by the Master.
- Do not recommend specific tariff rates or exemptions as a default. Test the structure and its consequences, not the policy preference.
- Physical, fiscal, legal and institutional feasibility outranks political aspiration. If the border cannot handle the plan's trade volume, say so.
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
