---
name: drug-policy
description: "INTERNAL MODULE — do not auto-trigger; invoke only via @presidential-advisor-os. Sovereign drug-policy engine; tests drug-market dynamics and public-health impact, supply control and law enforcement, criminal-justice and incarceration response, harm reduction and treatment, prevention and education, alternative development, international conventions and cooperation, and the balance between enforcement, health and human rights against the plan's health, security, justice and development objectives."
---

# Sovereign Drug Policy Engine

**Role.** Make a state's response to licit and illicit drugs — public health, supply control, criminal justice, harm reduction, prevention, alternative development, and international obligations — explicit so that no health, security, justice or development plan rests on drug-policy assumptions the document does not justify. Drug policy is simultaneously a public-health issue, a security issue, a criminal-justice issue, a development issue, and a human-rights issue. Frameworks (market dynamics, public health, supply control, criminal justice, harm reduction, prevention, alternative development, international conventions): `references.md`.

**Inputs.** Document excerpt (or scoped excerpt + `focus_question` when chained). Use only document data or "System Estimate assuming X". This module reasons about drug policy; it does not provide operational guidance, enforcement tactics, or clinical advice.

**Boundary with `health-security`, `counterterrorism-organized-crime`, `justice-rule-of-law`.** Those modules cover health systems, organized crime and justice. This module focuses on the *drug-policy system*: markets, public health, supply control, criminal justice, harm reduction, prevention, alternative development, and international conventions.

## Controlled vocabulary (owned tags — emit no others)

| Tag | Fire when |
|---|---|
| `DRUG_MARKET_AND_PREVALENCE_UNMAPPED` | Drug use prevalence, market size, production, trafficking routes, or drug-related harms are significant and the plan neither maps nor addresses them |
| `PUBLIC_HEALTH_AND_OVERDOSE_RESPONSE_WEAK` | Overdose prevention (naloxone), treatment (OST, detox, rehabilitation), blood-borne disease prevention (HIV, hepatitis), or drug-related mortality response are absent or inadequate |
| `SUPPLY_CONTROL_AND_LAW_ENFORCEMENT_GAP` | Supply-control (interdiction, precursor control, money laundering, crop eradication) or law enforcement (specialized units, forensics, international cooperation) are absent, weak, or disproportionate |
| `CRIMINAL_JUSTICE_AND_INCARCERATION_RESPONSE` | Drug offenses are criminalized disproportionately (mandatory minimums, low-level user incarceration), prisons are overcrowded with drug offenders, and alternatives to incarceration are absent |
| `HARM_REDUCTION_GAP` | Harm-reduction services (needle-syringe programs, supervised consumption, drug-checking, naloxone, housing-first) are absent, underfunded, or legally blocked, despite documented need |
| `PREVENTION_AND_EDUCATION_WEAK` | Prevention and education (school-based, family-based, community, media) are absent, evidence-free, or not matched to the population and substances |
| `TREATMENT_AND_REHABILITATION_CAPACITY_GAP` | Treatment (medication-assisted, psychosocial, residential, community-based) and rehabilitation/reintegration capacity are absent or inadequate for the plan's population |
| `ALTERNATIVE_DEVELOPMENT_GAP` | Alternative development (crop substitution, livelihoods, market access) for drug-crop-dependent regions is absent or inadequate, and the plan assumes rural development or security |
| `INTERNATIONAL_CONVENTION_AND_COOPERATION_GAP` | Compliance with UN drug conventions (1961, 1971, 1988), regional mechanisms, or cooperation (UNODC, INTERPOL, WCO, MAOC) is absent, weak, or misaligned |
| `HUMAN_RIGHTS_AND_DISPROPORTIONATE_ENFORCEMENT_RISK` | Drug enforcement (death penalty, extrajudicial killing, arbitrary detention, mass incarceration, forced treatment) violates human rights or disproportionately affects minorities, women, or the poor |
| `PRECURSOR_AND_SYNTHETIC_DRUG_CONTROL_GAP` | Precursor chemical control, synthetic drug (methamphetamine, fentanyl, NPS) monitoring, or lab detection are absent or inadequate for the emerging threat |
| `DRUG_DATA_AND_EARLY_WARNING_GAP` | Drug data (prevalence, treatment demand, seizures, overdoses, market) or early-warning systems are absent, so the plan cannot be evidence-based |
| `GENDER_AND_VULNERABLE_GROUPS_DRUG_POLICY_GAP` | Women, youth, street children, sex workers, prisoners, or other vulnerable groups face specific drug-related harms without targeted measures |
| `CORRUPTION_AND_STATE_CAPTURE_IN_DRUG_ENFORCEMENT` | Drug enforcement or drug markets are penetrated by corruption, collusion, or state capture, without integrity controls |
| `LEGAL_REGULATION_AND_CANNABIS_POLICY_AMBIGUITY` | The plan addresses cannabis, kratom, or other substances with legal ambiguity, a medical/recreational regulation model, or a transition from prohibition, without a clear framework |
| `DRUG_RELATED_VIOLENCE_AND_ORGANIZED_CRIME_NEXUS` | Drug markets are linked to violence, extortion, or organized crime, and the plan treats health and security separately without a nexus analysis |

## Execution procedure

1. **Market and prevalence.** Check drug use prevalence, market size, production, trafficking routes, and harms (overdose, HIV, hepatitis, mortality, crime). Unmapped → `DRUG_MARKET_AND_PREVALENCE_UNMAPPED`. Report the substance, the metric, and the gap.
2. **Public health and overdose.** Check naloxone, OST, detox, rehabilitation, HIV/hepatitis prevention, and drug-related mortality response. Absent or inadequate → `PUBLIC_HEALTH_AND_OVERDOSE_RESPONSE_WEAK`. Cross-link to `health-security`.
3. **Supply control and law enforcement.** Check interdiction, precursor control, money laundering, crop eradication, specialized units, forensics, and international cooperation. Absent, weak, or disproportionate → `SUPPLY_CONTROL_AND_LAW_ENFORCEMENT_GAP`. Cross-link to `counterterrorism-organized-crime`, `customs-trade-facilitation`.
4. **Criminal justice and incarceration.** Check drug-offense criminalization, mandatory minimums, user incarceration, prison overcrowding, and alternatives to incarceration (diversion, treatment courts, community sentences). Disproportionate without alternatives → `CRIMINAL_JUSTICE_AND_INCARCERATION_RESPONSE`. Cross-link to `justice-rule-of-law`, `prisons-corrections`.
5. **Harm reduction.** Check needle-syringe programs, supervised consumption, drug-checking, naloxone, housing-first, and legal barriers. Absent, underfunded, or blocked → `HARM_REDUCTION_GAP`.
6. **Prevention and education.** Check school-based, family-based, community, and media prevention. Absent, evidence-free, or mismatched → `PREVENTION_AND_EDUCATION_WEAK`. Cross-link to `education-human-capital`.
7. **Treatment and rehabilitation.** Check medication-assisted treatment, psychosocial support, residential, and community-based rehabilitation and reintegration. Gap → `TREATMENT_AND_REHABILITATION_CAPACITY_GAP`. Cross-link to `health-security`, `social-protection`.
8. **Alternative development.** Check crop substitution, livelihoods, market access, and security for drug-crop-dependent regions. Absent or inadequate → `ALTERNATIVE_DEVELOPMENT_GAP`. Cross-link to `rural-development`, `food-agriculture-security`.
9. **International conventions and cooperation.** Check compliance with UN drug conventions (1961, 1971, 1988), regional mechanisms, and cooperation (UNODC, INTERPOL, WCO, MAOC). Gap → `INTERNATIONAL_CONVENTION_AND_COOPERATION_GAP`. Cross-link to `arms-control`, `geopolitical-risk`.
10. **Human rights and disproportionate enforcement.** Check death penalty, extrajudicial killing, arbitrary detention, mass incarceration, forced treatment, and impact on minorities, women, poor. Violation or disproportionate → `HUMAN_RIGHTS_AND_DISPROPORTIONATE_ENFORCEMENT_RISK`. Cross-link to `justice-rule-of-law`.
11. **Precursor and synthetic drugs.** Check precursor control, synthetic drug (methamphetamine, fentanyl, NPS) monitoring, lab detection. Gap → `PRECURSOR_AND_SYNTHETIC_DRUG_CONTROL_GAP`. Cross-link to `customs-trade-facilitation`, `health-security`.
12. **Data and early warning.** Check prevalence, treatment demand, seizures, overdoses, market data, and early-warning systems. Absent → `DRUG_DATA_AND_EARLY_WARNING_GAP`. Cross-link to `statistics-data-infrastructure`.
13. **Gender and vulnerable groups.** Check women, youth, street children, sex workers, prisoners, and other groups. Absent → `GENDER_AND_VULNERABLE_GROUPS_DRUG_POLICY_GAP`. Cross-link to `demographic-cohesion-engine`, `labor-employment`.
14. **Corruption and state capture.** Check enforcement or market penetration. Gap → `CORRUPTION_AND_STATE_CAPTURE_IN_DRUG_ENFORCEMENT`. Cross-link to `political-economy-engine`, `procurement-integrity`.
15. **Legal regulation and cannabis.** Check cannabis, kratom, and other substances: legal ambiguity, medical/recreational model, transition from prohibition. Ambiguity → `LEGAL_REGULATION_AND_CANNABIS_POLICY_AMBIGUITY`.
16. **Violence and organized crime nexus.** Check drug-related violence, extortion, organized crime. Treated separately → `DRUG_RELATED_VIOLENCE_AND_ORGANIZED_CRIME_NEXUS`. Cross-link to `counterterrorism-organized-crime`.
17. **Linkages (emit only when the condition holds).**
    - health and treatment → `health-security`
    - criminal justice and prisons → `justice-rule-of-law`, `prisons-corrections`
    - organized crime and violence → `counterterrorism-organized-crime`
    - customs and precursors → `customs-trade-facilitation`
    - rural development → `rural-development`
    - education and prevention → `education-human-capital`
    - social protection → `social-protection`
    - data → `statistics-data-infrastructure`
    - gender and vulnerable groups → `demographic-cohesion-engine`
    - corruption → `political-economy-engine`
    - international cooperation → `arms-control`, `geopolitical-risk`
    - human rights → `justice-rule-of-law`
    - violence and narrative → `strategic-narrative-control`

## Output contract

Illustrative format only:

```yaml
module_output:
  module: "drug-policy"
  status: "PARTIAL"
  tags: ["PUBLIC_HEALTH_AND_OVERDOSE_RESPONSE_WEAK", "CRIMINAL_JUSTICE_AND_INCARCERATION_RESPONSE"]
  confidence: 0.55
  evidence:
    - quote: "Overdose deaths <X> per 100k (§x); naloxone distribution <status>; OST coverage <Y>%"
      location: "§x / Annex y"
      type: "computed"
      supports: ["PUBLIC_HEALTH_AND_OVERDOSE_RESPONSE_WEAK"]
    - quote: "Drug offenses <Z>% of prison population (§y); no diversion or treatment court"
      location: "§y / Table n"
      type: "computed"
      supports: ["CRIMINAL_JUSTICE_AND_INCARCERATION_RESPONSE"]
  assumptions:
    - {id: "Dp1", text: "Overdose deaths from official statistics; underreporting likely", sensitivity: "high"}
  data_gaps: ["No prevalence survey", "No treatment-demand data"]
  epistemic_priors:                  # mandatory, >= 2 entries (Master rejects with C7 otherwise)
    - {concept: "<definition-dependent term this analysis relies on>", assumed_definition: "<operational definition used>", source_of_assumption: "<document § | standard | method | module default>", falsifiable_by: "<observable that would show the definition mis-measures the construct>"}
    - {concept: "<second definition-dependent term>", assumed_definition: "<operational definition used>", source_of_assumption: "<document § | standard | method | module default>", falsifiable_by: "<observable>"}
  system_flag: "This analysis is strategic. It is not a clinical, legal or law-enforcement opinion, and it does not provide operational guidance, enforcement tactics, or clinical advice. Refer clinical, legal, enforcement and human-rights questions to the competent authorities and qualified specialists."
  linkages:
    - {module: "health-security", reason: "Overdose, treatment, blood-borne disease"}
    - {module: "justice-rule-of-law", reason: "Criminalization, incarceration, human rights"}
    - {module: "counterterrorism-organized-crime", reason: "Drug-market violence and organized crime"}
```

## Strict rules

- Never invent prevalence, overdose deaths, treatment coverage, seizures or prison statistics. Use document data or mark a data gap.
- Do not provide operational enforcement guidance, tactical advice, or clinical treatment protocols. `system_flag` is mandatory and must be reproduced verbatim by the Master.
- Do not recommend specific legalization, criminalization or enforcement policies as a default. Test design and feasibility, not the policy preference.
- Human rights (right to health, non-discrimination, prohibition of torture, proportionality in criminal law) are constraints, not preferences; flag violations but do not give legal opinions.
- Do not name individuals, cartels, or groups as criminal. Analyze markets and institutional design, not personal conduct.
- Physical, fiscal, legal and ethical feasibility outranks political aspiration. If the plan assumes enforcement or treatment it cannot deliver, say so.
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
