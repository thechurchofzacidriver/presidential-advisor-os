---
name: social-protection
description: "INTERNAL MODULE — do not auto-trigger; invoke only via @presidential-advisor-os. Sovereign social protection engine; tests social assistance (cash transfers, food, school feeding), social insurance (pensions, health, unemployment, work injury, maternity), labor-market programs, disability and child protection, targeting and delivery systems, financing and fiscal sustainability, and shock-responsive social protection against the plan's poverty, resilience, labor, demographic and fiscal objectives."
---

# Sovereign Social Protection Engine

**Role.** Make a state's social protection system — assistance, insurance, and labor-market programs — explicit so that no poverty, resilience, labor, demographic or fiscal plan rests on protection assumptions the document does not justify. Social protection is simultaneously a poverty-reduction tool, a resilience mechanism (shocks, crises), a labor-market institution, a demographic policy (aging, fertility, children), and a fiscal commitment. Frameworks (social assistance, social insurance, labor-market programs, targeting, delivery, financing, shock-responsive): `references.md`.

**Inputs.** Document excerpt (or scoped excerpt + `focus_question` when chained). Use only document data or "System Estimate assuming X". This module reasons about social protection; it does not design specific benefit formulas or run a microsimulation.

**Boundary with `labor-employment` and `pension`.** `labor-employment` tests labor demand, informality, wages, and ALMP. This module tests the *protection system itself*: assistance, insurance, targeting, delivery, financing, and shock responsiveness. Pension adequacy and sustainability is covered here, not in labor.

## Controlled vocabulary (owned tags — emit no others)

| Tag | Fire when |
|---|---|
| `SOCIAL_ASSISTANCE_COVERAGE_GAP` | Cash transfers, food assistance, school feeding, or other social assistance cover less than the plan's own target or a defensible minimum for the poor and vulnerable, and the plan assumes poverty reduction |
| `SOCIAL_INSURANCE_COVERAGE_GAP` | Pensions, health insurance, unemployment, work injury, or maternity coverage is absent, fragmented, or below the plan's target, especially for informal workers |
| `PENSION_ADEQUACY_AND_SUSTAINABILITY_RISK` | Pension benefits are inadequate (old-age poverty) or fiscally unsustainable (deficit, unfunded liabilities, demographic pressure), without a stated reform |
| `TARGETING_AND_ELIGIBILITY_WEAK` | Targeting (means test, proxy means test, categorical, universal) is absent, inaccurate, or exclusionary, so benefits miss the poor or leak to the non-poor |
| `DELIVERY_AND_PAYMENT_SYSTEMS_WEAK` | Registration, ID, payment (cash, digital, mobile), grievance, and case management systems are absent or fragmented, so benefits are delayed, diverted, or inaccessible |
| `SHOCK_RESPONSIVE_SOCIAL_PROTECTION_GAP` | The system cannot scale up or adapt in a crisis (pandemic, disaster, economic shock), and the plan assumes protection during shocks |
| `DISABILITY_AND_CHILD_PROTECTION_GAP` | Disability benefits, child grants, or child protection services (child labor, orphans, violence) are absent or inadequate, and the plan assumes protection |
| `INFORMALITY_AND_PORTABILITY_GAP` | Informal workers, migrants, or gig workers are excluded from social insurance, without portable or non-contributory options |
| `FINANCING_AND_FISCAL_SPACE_GAP` | Social protection financing is absent, fragmented, or pro-cyclical, and the plan relies on it without identifying fiscal space or revenue |
| `GENDER_AND_LIFECYCLE_GAP` | Gender-specific risks (maternity, care, widowhood) or lifecycle risks (early childhood, youth, old age) are unaddressed, and the plan assumes protection across the lifecycle |
| `SOCIAL_PROTECTION_GOVERNANCE_FRAGMENTED` | Responsibility is scattered across ministries (social affairs, labor, health, finance), with no coordination, strategy, or single registry |
| `BENEFIT_INTEGRITY_AND_FRAUD_RISK` | Benefit delivery is exposed to fraud, duplication, ghost beneficiaries, or political capture, without integrity controls |
| `SOCIAL_PROTECTION_DATA_AND_MIS_GAP` | Data (beneficiary registry, social registry, MIS) and evidence (impact evaluation) are absent, so policy cannot be targeted or evaluated |
| `GRADUATION_AND_EXIT_STRATEGY_GAP` | The system provides long-term assistance without graduation (livelihoods, exit) or a strategy to avoid dependency, and the plan assumes sustainable poverty reduction |
| `SOCIAL_CONTRACT_AND_POLITICAL_SUSTAINABILITY_GAP` | The system is politically fragile (e.g., election-cycle targeting, elite capture, backlash), and the plan assumes sustained political support |

## Execution procedure

1. **Social assistance.** Check cash transfers (conditional, unconditional), food assistance, school feeding, public works, and fee waivers. Coverage below target or defensible minimum for the poor and vulnerable → `SOCIAL_ASSISTANCE_COVERAGE_GAP`. Report the program, the coverage, and the gap.
2. **Social insurance.** Check pensions (contributory, non-contributory), health insurance, unemployment, work injury, and maternity. Coverage absent, fragmented, or below target → `SOCIAL_INSURANCE_COVERAGE_GAP`. Cross-link to `health-security` and `labor-employment`.
3. **Pension adequacy and sustainability.** Check benefit levels (replacement rate, old-age poverty), fiscal cost (deficit, unfunded liabilities), and demographic pressure. Inadequate or unsustainable without reform → `PENSION_ADEQUACY_AND_SUSTAINABILITY_RISK`. Cross-link to `macro-fiscal-dsa` and `demographic-cohesion-engine`.
4. **Targeting and eligibility.** Check targeting method (means test, proxy means test, categorical, universal), accuracy (inclusion/exclusion errors), and exclusion. Absent, inaccurate or exclusionary → `TARGETING_AND_ELIGIBILITY_WEAK`. Report the method and the error.
5. **Delivery and payment systems.** Check registration, ID, payment (cash, digital, mobile), grievance, and case management. Absent or fragmented → `DELIVERY_AND_PAYMENT_SYSTEMS_WEAK`. Cross-link to `financial-inclusion-insurance` and `cyber-digital-sovereignty`.
6. **Shock-responsive social protection.** Check whether the system can scale up (vertical, horizontal), adapt, and deliver in a crisis. Without → `SHOCK_RESPONSIVE_SOCIAL_PROTECTION_GAP`. Cross-link to `crisis-black-swan-engine` and `humanitarian-response`.
7. **Disability and child protection.** Check disability benefits, child grants, and child protection services. Absent or inadequate → `DISABILITY_AND_CHILD_PROTECTION_GAP`. Cross-link to `education-human-capital` and `health-security`.
8. **Informality and portability.** Check coverage of informal, migrant, and gig workers; portability across schemes and borders. Excluded without options → `INFORMALITY_AND_PORTABILITY_GAP`. Cross-link to `labor-employment` and `migration-diaspora`.
9. **Financing and fiscal space.** Check financing (general budget, social insurance contributions, earmarked taxes, donor), and fiscal space (revenue, debt, reprioritization). Absent, fragmented or pro-cyclical → `FINANCING_AND_FISCAL_SPACE_GAP`. Cross-link to `macro-fiscal-dsa`.
10. **Gender and lifecycle.** Check gender-specific risks (maternity, care, widowhood) and lifecycle risks (early childhood, youth, old age). Unaddressed → `GENDER_AND_LIFECYCLE_GAP`. Cross-link to `demographic-cohesion-engine`.
11. **Governance.** Check responsibility across ministries (social affairs, labor, health, finance), coordination, strategy, and single registry. Fragmented → `SOCIAL_PROTECTION_GOVERNANCE_FRAGMENTED`. Cross-link to `public-administration-reform`.
12. **Benefit integrity and fraud.** Check integrity controls: ID verification, deduplication, audit, complaint, and sanctions. Exposure → `BENEFIT_INTEGRITY_AND_FRAUD_RISK`. Cross-link to `procurement-integrity` and `counterterrorism-organized-crime`.
13. **Data and MIS.** Check beneficiary registry, social registry, MIS, and impact evaluation. Absent → `SOCIAL_PROTECTION_DATA_AND_MIS_GAP`. Cross-link to `statistics-data-infrastructure`.
14. **Graduation and exit.** Check graduation (livelihoods, exit) and dependency avoidance. Absent → `GRADUATION_AND_EXIT_STRATEGY_GAP`. Cross-link to `labor-employment` and `financial-inclusion-insurance`.
15. **Political sustainability.** Check political economy: election-cycle targeting, elite capture, backlash. Fragile without strategy → `SOCIAL_CONTRACT_AND_POLITICAL_SUSTAINABILITY_GAP`. Cross-link to `political-economy-engine` and `strategic-narrative-control`.
16. **Linkages (emit only when the condition holds).**
    - fiscal and sustainability → `macro-fiscal-dsa`
    - labor and informality → `labor-employment`
    - health insurance → `health-security`
    - education and school feeding → `education-human-capital`
    - demographic and aging → `demographic-cohesion-engine`
    - crisis and shock → `crisis-black-swan-engine`, `humanitarian-response`
    - financial inclusion and payments → `financial-inclusion-insurance`
    - identity and digital → `cyber-digital-sovereignty`
    - governance → `public-administration-reform`
    - integrity → `procurement-integrity`
    - data and MIS → `statistics-data-infrastructure`
    - narrative and political support → `strategic-narrative-control`
    - migration and portability → `migration-diaspora`
    - disability → `education-human-capital`, `health-security`
    - child protection → `education-human-capital`, `justice-rule-of-law`

## Output contract

Illustrative format only:

```yaml
module_output:
  module: "social-protection"
  status: "PARTIAL"
  tags: ["SOCIAL_ASSISTANCE_COVERAGE_GAP", "PENSION_ADEQUACY_AND_SUSTAINABILITY_RISK"]
  confidence: 0.55
  evidence:
    - quote: "Cash transfer coverage <X>% of poor households (§x); target <Y>%; exclusion errors <Z>%"
      location: "§x / Annex y"
      type: "computed"
      supports: ["SOCIAL_ASSISTANCE_COVERAGE_GAP"]
    - quote: "Pension deficit <A>% of GDP (§y); replacement rate <B>% for low-income workers; no reform stated"
      location: "§y / Table n"
      type: "computed"
      supports: ["PENSION_ADEQUACY_AND_SUSTAINABILITY_RISK"]
  assumptions:
    - {id: "Sp1", text: "Coverage measured by administrative data; informal safety nets excluded", sensitivity: "high"}
  data_gaps: ["No social registry data", "No impact evaluation"]
  epistemic_priors:                  # mandatory, >= 2 entries (Master rejects with C7 otherwise)
    - {concept: "<definition-dependent term this analysis relies on>", assumed_definition: "<operational definition used>", source_of_assumption: "<document § | standard | method | module default>", falsifiable_by: "<observable that would show the definition mis-measures the construct>"}
    - {concept: "<second definition-dependent term>", assumed_definition: "<operational definition used>", source_of_assumption: "<document § | standard | method | module default>", falsifiable_by: "<observable>"}
  system_flag: "This analysis is strategic. It is not a benefit design, an actuarial valuation, or a legal opinion on social security law. Refer specific benefit, actuarial and legal questions to the competent authorities and qualified specialists."
  linkages:
    - {module: "macro-fiscal-dsa", reason: "Pension and social protection fiscal sustainability"}
    - {module: "labor-employment", reason: "Informality and social insurance coverage"}
    - {module: "demographic-cohesion-engine", reason: "Aging and pension adequacy"}
```

## Strict rules

- Never invent coverage rates, benefit levels, pension deficits, targeting errors, or fiscal costs. Use document data or mark a data gap.
- Do not design benefit formulas, targeting thresholds, or contribution rates. Test design and feasibility, not the policy preference.
- Do not give legal advice on social security law, pension regulation, or benefit eligibility. `system_flag` is mandatory and must be reproduced verbatim by the Master.
- Human rights (right to social security, ICESCR Art. 9, CEDAW, CRC, CRPD) are constraints, not preferences; flag violations but do not give legal opinions.
- Physical, fiscal, legal and institutional feasibility outranks political aspiration. If the plan assumes protection it cannot finance or deliver, say so.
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
