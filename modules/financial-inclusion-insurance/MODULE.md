---
name: financial-inclusion-insurance
description: "INTERNAL MODULE — do not auto-trigger; invoke only via @presidential-advisor-os. Sovereign financial inclusion and insurance engine; tests account ownership and usage, digital financial services and mobile money, MSME finance and credit registries, savings and payments infrastructure, insurance penetration and protection gaps, consumer protection and financial capability, and gender and rural inclusion against the plan's development, poverty, resilience and financial-stability objectives."
---

# Sovereign Financial Inclusion & Insurance Engine

**Role.** Make financial inclusion and insurance explicit so that no development, poverty, resilience or financial-stability plan rests on inclusion assumptions the document does not justify. Financial inclusion is simultaneously a development tool (poverty reduction, MSME growth), a resilience tool (insurance, savings), a financial-stability dimension (consumer protection, AML/CFT), and a gender/equity issue. Frameworks (account ownership, digital financial services, MSME finance, credit registries, insurance, consumer protection, capability, gender and rural inclusion): `references.md`.

**Inputs.** Document excerpt (or scoped excerpt + `focus_question` when chained). Use only document data or "System Estimate assuming X". This module reasons about financial inclusion and insurance; it does not design specific financial products or price insurance premiums.

**Boundary with `financial-regulation`.** `financial-regulation` tests prudential regulation and stability. This module tests *inclusion and insurance* — access, usage, quality, and protection gaps for households and MSMEs.

## Controlled vocabulary (owned tags — emit no others)

| Tag | Fire when |
|---|---|
| `ACCOUNT_OWNERSHIP_AND_USAGE_GAP` | Account ownership (adults with an account at a formal institution) or active usage (dormant accounts, cash-only) is below the plan's own target or a defensible threshold, and the plan assumes inclusion |
| `DIGITAL_FINANCIAL_SERVICES_IMMATURE` | Mobile money, digital payments, fintech, or agent networks are absent, fragmented, or not interoperable, and the plan relies on digital financial services |
| `MSME_FINANCE_GAP` | MSME access to credit, equity, or guarantee schemes is absent or inadequate relative to the plan's MSME or employment objectives, with a documented finance gap |
| `CREDIT_INFRASTRUCTURE_WEAK` | Credit registries, bureaus, secured-transaction frameworks, or movable-collateral registries are absent, fragmented or unreliable, so lenders cannot assess risk and lend |
| `PAYMENTS_INFRASTRUCTURE_GAP` | Retail payments, interbank settlement, remittances, or cross-border payments are slow, costly or exclusionary, and the plan relies on efficient payments |
| `INSURANCE_PENETRATION_AND_PROTECTION_GAP` | Insurance penetration (premiums/GDP), density (per capita), or protection gaps (health, life, agriculture, catastrophe, MSME) are below the plan's target or a defensible minimum, and the plan assumes risk transfer |
| `AGRICULTURAL_AND_CLIMATE_INSURANCE_GAP` | Agricultural, weather-index, or climate-risk insurance is absent or inadequate for the plan's agricultural or climate-resilience objectives |
| `CONSUMER_PROTECTION_AND_MARKET_CONDUCT_GAP` | Consumer protection (disclosure, fair treatment, complaints, dispute resolution), market conduct supervision, or over-indebtedness safeguards are absent or weak, exposing consumers to abuse |
| `FINANCIAL_CAPABILITY_AND_LITERACY_GAP` | Financial literacy, capability, or education is absent or weak, so households cannot use financial services effectively or avoid fraud |
| `GENDER_AND_RURAL_INCLUSION_GAP` | Gender, rural, disability, or informal-sector gaps in account ownership, credit, insurance, or digital access are significant and unaddressed |
| `INFORMAL_AND_SACCO_SECTOR_UNGOVERNED` | Informal financial services (savings groups, ROSCAs, moneylenders, SACCOs, cooperatives) are significant and ungoverned, without proportionate regulation or consumer safeguards |
| `FINANCIAL_INCLUSION_DATA_AND_STRATEGY_GAP` | Financial inclusion data (Findex, NFIS, supply-side), a national strategy (NFIS), or coordination mechanism is absent, so policy cannot be evidence-based |
| `DFS_INTEROPERABILITY_AND_COMPETITION_GAP` | Mobile money, bank, and fintech systems are non-interoperable or concentrated, so the plan's digital financial services are siloed or extractive |
| `FRAUD_AND_CYBER_RISK_IN_DFS` | Digital financial services are exposed to fraud, cyber, SIM-swap, or agent misconduct without mitigation, undermining trust and inclusion |
| `INSURANCE_SUPERVISION_AND_CAPACITY_GAP` | Insurance supervision (solvency, market conduct, product approval, actuarial) is absent or weak, so insurance markets cannot grow safely |

## Execution procedure

1. **Account ownership and usage.** Check account ownership (Findex: % adults), gender gap, rural gap, and active usage (dormant, cash-only). Below target or defensible threshold → `ACCOUNT_OWNERSHIP_AND_USAGE_GAP`. Report the metric, the gap, and the source.
2. **Digital financial services.** Check mobile money, digital payments, fintech, agent networks, and interoperability. Absent, fragmented or non-interoperable → `DIGITAL_FINANCIAL_SERVICES_IMMATURE`. Cross-link to `telecommunications-digital-infrastructure` and `cyber-digital-sovereignty`.
3. **MSME finance.** Check MSME access to credit, equity, guarantees, and leasing; the finance gap (IFC estimates); and the plan's MSME/employment objectives. Gap → `MSME_FINANCE_GAP`. Cross-link to `labor-employment` and `industrial-diagnostics`.
4. **Credit infrastructure.** Check credit registries (public, private), credit bureaus, secured-transaction frameworks, and movable-collateral registries. Weak → `CREDIT_INFRASTRUCTURE_WEAK`. Cross-link to `financial-regulation` and `justice-rule-of-law`.
5. **Payments infrastructure.** Check retail payments (cards, mobile, QR), interbank settlement (RTGS, ACH), remittances (cost, corridors), and cross-border payments. Slow, costly or exclusionary → `PAYMENTS_INFRASTRUCTURE_GAP`. Cross-link to `monetary-trilemma` and `customs-trade-facilitation`.
6. **Insurance penetration and protection.** Check insurance penetration (premiums/GDP), density, and protection gaps: health, life, agriculture, catastrophe, MSME. Below target or defensible minimum → `INSURANCE_PENETRATION_AND_PROTECTION_GAP`. Cross-link to `health-security`, `climate-policy`, `crisis-black-swan-engine`.
7. **Agricultural and climate insurance.** Check agricultural, weather-index, and climate-risk insurance: products, subsidies, reinsurance, and delivery. Gap → `AGRICULTURAL_AND_CLIMATE_INSURANCE_GAP`. Cross-link to `food-agriculture-security` and `climate-policy`.
8. **Consumer protection.** Check disclosure, fair treatment, complaints, dispute resolution, market-conduct supervision, and over-indebtedness safeguards. Gap → `CONSUMER_PROTECTION_AND_MARKET_CONDUCT_GAP`. Cross-link to `justice-rule-of-law` and `competition-antitrust`.
9. **Financial capability.** Check financial literacy, capability, and education. Gap → `FINANCIAL_CAPABILITY_AND_LITERACY_GAP`. Cross-link to `education-human-capital`.
10. **Gender and rural inclusion.** Check gender, rural, disability, and informal-sector gaps. Significant and unaddressed → `GENDER_AND_RURAL_INCLUSION_GAP`. Cross-link to `demographic-cohesion-engine` and `labor-employment`.
11. **Informal and SACCO sector.** Check informal financial services (savings groups, ROSCAs, moneylenders, SACCOs, cooperatives) and their governance. Ungoverned → `INFORMAL_AND_SACCO_SECTOR_UNGOVERNED`. Cross-link to `financial-regulation`.
12. **Data and strategy.** Check financial inclusion data (Findex, NFIS, supply-side), national strategy, and coordination. Absent → `FINANCIAL_INCLUSION_DATA_AND_STRATEGY_GAP`. Cross-link to `statistics-data-infrastructure`.
13. **DFS interoperability and competition.** Check interoperability (mobile money-bank-fintech), market concentration, and pricing. Non-interoperable or concentrated → `DFS_INTEROPERABILITY_AND_COMPETITION_GAP`. Cross-link to `competition-antitrust` and `telecommunications-digital-infrastructure`.
14. **Fraud and cyber risk.** Check DFS fraud, cyber, SIM-swap, agent misconduct, and consumer redress. Without mitigation → `FRAUD_AND_CYBER_RISK_IN_DFS`. Cross-link to `cyber-digital-sovereignty` and `counterterrorism-organized-crime`.
15. **Insurance supervision.** Check solvency, market conduct, product approval, actuarial capacity, and reinsurance. Weak → `INSURANCE_SUPERVISION_AND_CAPACITY_GAP`. Cross-link to `financial-regulation`.
16. **Linkages (emit only when the condition holds).**
    - financial stability and prudential → `financial-regulation`
    - payments and monetary → `monetary-trilemma`
    - digital and cyber → `cyber-digital-sovereignty`, `telecommunications-digital-infrastructure`
    - MSME and employment → `labor-employment`, `industrial-diagnostics`
    - health and insurance → `health-security`
    - agriculture and climate insurance → `food-agriculture-security`, `climate-policy`
    - crisis and catastrophe → `crisis-black-swan-engine`
    - consumer protection and justice → `justice-rule-of-law`
    - capability and literacy → `education-human-capital`
    - gender and cohesion → `demographic-cohesion-engine`
    - migration and remittances → `migration-diaspora`
    - data and statistics → `statistics-data-infrastructure`
    - competition in DFS → `competition-antitrust`
    - informal sector and labor → `labor-employment`
    - housing finance → `housing-urbanization`

## Output contract

Illustrative format only:

```yaml
module_output:
  module: "financial-inclusion-insurance"
  status: "PARTIAL"
  tags: ["MSME_FINANCE_GAP", "INSURANCE_PENETRATION_AND_PROTECTION_GAP"]
  confidence: 0.55
  evidence:
    - quote: "MSME finance gap <X>% of GDP (§x); no guarantee scheme or credit registry stated"
      location: "§x / Annex y"
      type: "computed"
      supports: ["MSME_FINANCE_GAP"]
    - quote: "Insurance penetration <Y>% of GDP (Table n); catastrophe and agricultural coverage <Z>%"
      location: "Table n"
      type: "document"
      supports: ["INSURANCE_PENETRATION_AND_PROTECTION_GAP"]
  assumptions:
    - {id: "Fi1", text: "MSME gap estimate uses IFC methodology; informal firms excluded", sensitivity: "high"}
  data_gaps: ["No Findex data for <year>", "No insurance protection-gap study"]
  epistemic_priors:                  # mandatory, >= 2 entries (Master rejects with C7 otherwise)
    - {concept: "<definition-dependent term this analysis relies on>", assumed_definition: "<operational definition used>", source_of_assumption: "<document § | standard | method | module default>", falsifiable_by: "<observable that would show the definition mis-measures the construct>"}
    - {concept: "<second definition-dependent term>", assumed_definition: "<operational definition used>", source_of_assumption: "<document § | standard | method | module default>", falsifiable_by: "<observable>"}
  system_flag: "This analysis is strategic. It is not a financial-product design, an actuarial analysis, or a legal opinion on insurance or consumer-protection law. Refer specific product, actuarial and legal questions to the competent authorities and qualified specialists."
  linkages:
    - {module: "financial-regulation", reason: "Consumer protection and insurance supervision"}
    - {module: "labor-employment", reason: "MSME finance and job creation"}
    - {module: "health-security", reason: "Health insurance and out-of-pocket protection"}
```

## Strict rules

- Never invent account ownership, finance gaps, insurance penetration, or fraud statistics. Use document data or mark a data gap.
- Do not design specific financial products, price premiums, or recommend specific providers. Test design and feasibility, not the product or provider preference.
- Do not give legal advice on consumer protection, insurance regulation, or DFS licensing. `system_flag` is mandatory and must be reproduced verbatim by the Master.
- Consumer protection, gender equality and rural inclusion are constraints, not preferences; flag violations but do not give legal opinions.
- Physical, fiscal, legal and institutional feasibility outranks political aspiration. If the plan assumes inclusion or insurance it cannot deliver, say so.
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
