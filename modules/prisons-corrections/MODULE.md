---
name: prisons-corrections
description: "INTERNAL MODULE — do not auto-trigger; invoke only via @presidential-advisor-os. Sovereign prisons and corrections engine; tests prison capacity and overcrowding, pre-trial detention and remand, prison conditions and dignity, rehabilitation and reintegration, prison labor and vocational training, alternatives to incarceration, juvenile justice, prison health (including mental health, HIV, TB), prison security and radicalization, prison governance and staffing, and community corrections against the plan's justice, security, health, labor and human-rights objectives."
---

# Sovereign Prisons & Corrections Engine

**Role.** Make the prison and corrections system — capacity, conditions, rehabilitation, alternatives, health, security, governance — explicit so that no justice, security, health, labor or human-rights plan rests on prison assumptions the document does not justify. Prisons are simultaneously a justice institution, a public-health setting, a security risk, a fiscal commitment and a human-rights test. Frameworks (capacity and overcrowding, pre-trial detention, conditions, rehabilitation, labor and vocational training, alternatives, juvenile justice, prison health, security and radicalization, governance, community corrections): `references.md`.

**Inputs.** Document excerpt (or scoped excerpt + `focus_question` when chained). Use only document data or "System Estimate assuming X". This module reasons about prisons and corrections; it does not adjudicate cases, produce operational security plans, or give clinical advice.

**Boundary with `justice-rule-of-law`, `drug-policy`, `health-security`, `counterterrorism-organized-crime`.** Those modules cover courts, drug policy, health systems, and terrorism/OC. This module focuses on the *prison system itself*: capacity, conditions, rehabilitation, health, security, governance, and community corrections.

## Controlled vocabulary (owned tags — emit no others)

| Tag | Fire when |
|---|---|
| `PRISON_OVERCROWDING_AND_CAPACITY_CRISIS` | Prison occupancy exceeds the plan's own target or a defensible threshold (e.g., > 110–120% of capacity), with documented consequences for health, safety, and rehabilitation |
| `PRE_TRIAL_DETENTION_OVERUSE` | Pre-trial detainees exceed a defensible share of the prison population, or pre-trial detention is used routinely for non-violent offenses without judicial review, bail, or alternatives |
| `PRISON_CONDITIONS_AND_DIGNITY_GAP` | Conditions (space, sanitation, food, water, ventilation, light, medical care, protection from violence) violate minimum standards (Mandela Rules) without remediation |
| `REHABILITATION_AND_REINTEGRATION_GAP` | Education, vocational training, psychosocial support, substance-use treatment, family contact, or post-release reintegration are absent or inadequate for the plan's recidivism or social-reintegration objectives |
| `PRISON_LABOR_AND_VOCATIONAL_TRAINING_GAP` | Prison labor (forced, exploitative, or absent) or vocational training (skills, certification, market relevance) is inadequate for the plan's rehabilitation or labor objectives |
| `ALTERNATIVES_TO_INCARCERATION_WEAK` | Diversion, bail, probation, community service, electronic monitoring, or restorative justice are absent, under-resourced, or not applied to eligible offenders |
| `JUVENILE_JUSTICE_GAP` | Juvenile detention, child-friendly procedures, diversion, education, family contact, or reintegration are absent or inadequate, and the plan addresses youth justice |
| `PRISON_HEALTH_AND_MENTAL_HEALTH_GAP` | Prison health (primary care, mental health, HIV, TB, hepatitis, substance use, reproductive health) is absent or inadequate, with public-health and human-rights consequences |
| `PRISON_SECURITY_AND_RADICALIZATION_RISK` | Prison security (staffing, surveillance, contraband, gang violence) or radicalization/recruitment (extremist, gang) is significant and unaddressed |
| `PRISON_GOVERNANCE_AND_STAFFING_WEAK` | Prison governance (independence, oversight, complaints, inspection) or staffing (ratios, training, pay, corruption) is weak, undermining safety, dignity and rehabilitation |
| `COMMUNITY_CORRECTIONS_AND_PROBATION_GAP` | Probation, parole, community corrections, and post-release supervision are absent, under-resourced, or not integrated with rehabilitation |
| `RECIDIVISM_AND_REOFFENDING_UNMEASURED` | Recidivism and reoffending data, or the impact of rehabilitation programs, are absent, so the plan's correctional objectives cannot be evaluated |
| `PRISON_DATA_AND_INFORMATION_GAP` | Prison data (population, capacity, demographics, offenses, health, recidivism) is absent or unreliable, so the plan's prison assumptions cannot be tested |
| `GENDER_AND_VULNERABLE_GROUPS_IN_PRISON_GAP` | Women, children in prison with mothers, LGBTI, persons with disabilities, foreign nationals, or other vulnerable groups face specific risks without targeted measures |
| `PRISON_FISCAL_COST_AND_EFFICIENCY_GAP` | Prison cost (per prisoner, per day), cost-effectiveness, or budget adequacy is absent, and the plan assumes correctional capacity without financing |
| `PRISON_AND_SOCIAL_REINTEGRATION_LINK_GAP` | The prison system is disconnected from social protection, housing, employment, health, and family services, undermining reintegration and increasing recidivism |

## Execution procedure

1. **Overcrowding and capacity.** Check prison population, capacity, and occupancy rate. Above the plan's own target or a defensible threshold (110–120%) with documented consequences → `PRISON_OVERCROWDING_AND_CAPACITY_CRISIS`. Report the metric, the standard, and the gap.
2. **Pre-trial detention.** Check pre-trial detainee share, duration, offense types, and use of bail, judicial review, and alternatives. Routine use for non-violent offenses without review → `PRE_TRIAL_DETENTION_OVERUSE`. Cross-link to `justice-rule-of-law`.
3. **Conditions and dignity.** Check space, sanitation, food, water, ventilation, light, medical care, and protection from violence, against the Mandela Rules and Bangkok Rules. Violation without remediation → `PRISON_CONDITIONS_AND_DIGNITY_GAP`. Cross-link to `health-security`, `water-resources-management`.
4. **Rehabilitation and reintegration.** Check education, vocational training, psychosocial support, substance-use treatment, family contact, and post-release reintegration. Absent or inadequate → `REHABILITATION_AND_REINTEGRATION_GAP`. Cross-link to `education-human-capital`, `labor-employment`, `social-protection`.
5. **Prison labor and vocational training.** Check prison labor (forced, exploitative, absent) and vocational training (skills, certification, market relevance). Inadequate → `PRISON_LABOR_AND_VOCATIONAL_TRAINING_GAP`. Cross-link to `labor-employment`.
6. **Alternatives to incarceration.** Check diversion, bail, probation, community service, electronic monitoring, and restorative justice. Absent, under-resourced, or not applied → `ALTERNATIVES_TO_INCARCERATION_WEAK`. Cross-link to `justice-rule-of-law`, `drug-policy`.
7. **Juvenile justice.** Check juvenile detention, child-friendly procedures, diversion, education, family contact, and reintegration. Gap → `JUVENILE_JUSTICE_GAP`. Cross-link to `justice-rule-of-law`, `education-human-capital`.
8. **Prison health.** Check primary care, mental health, HIV, TB, hepatitis, substance use, and reproductive health. Gap → `PRISON_HEALTH_AND_MENTAL_HEALTH_GAP`. Cross-link to `health-security`, `drug-policy`.
9. **Security and radicalization.** Check staffing, surveillance, contraband, gang violence, and radicalization/recruitment. Significant and unaddressed → `PRISON_SECURITY_AND_RADICALIZATION_RISK`. Cross-link to `counterterrorism-organized-crime`, `defense-strategy`.
10. **Governance and staffing.** Check independence, oversight, complaints, inspection, staffing ratios, training, pay, and corruption. Weak → `PRISON_GOVERNANCE_AND_STAFFING_WEAK`. Cross-link to `public-administration-reform`, `procurement-integrity`.
11. **Community corrections and probation.** Check probation, parole, community corrections, and post-release supervision. Gap → `COMMUNITY_CORRECTIONS_AND_PROBATION_GAP`. Cross-link to `justice-rule-of-law`.
12. **Recidivism and reoffending.** Check recidivism data and program impact. Absent → `RECIDIVISM_AND_REOFFENDING_UNMEASURED`. Cross-link to `statistics-data-infrastructure`.
13. **Prison data.** Check population, capacity, demographics, offenses, health, and recidivism data. Absent or unreliable → `PRISON_DATA_AND_INFORMATION_GAP`. Cross-link to `statistics-data-infrastructure`.
14. **Gender and vulnerable groups.** Check women, children in prison with mothers, LGBTI, persons with disabilities, foreign nationals. Absent → `GENDER_AND_VULNERABLE_GROUPS_IN_PRISON_GAP`. Cross-link to `demographic-cohesion-engine`, `migration-diaspora`.
15. **Fiscal cost and efficiency.** Check cost per prisoner, cost-effectiveness, and budget adequacy. Absent → `PRISON_FISCAL_COST_AND_EFFICIENCY_GAP`. Cross-link to `macro-fiscal-dsa`.
16. **Reintegration link.** Check connection with social protection, housing, employment, health, and family services. Disconnected → `PRISON_AND_SOCIAL_REINTEGRATION_LINK_GAP`. Cross-link to `social-protection`, `housing-urbanization`, `labor-employment`.
17. **Linkages (emit only when the condition holds).**
    - justice and courts → `justice-rule-of-law`
    - drug policy → `drug-policy`
    - health → `health-security`
    - education and skills → `education-human-capital`
    - labor and employment → `labor-employment`
    - social protection → `social-protection`
    - housing → `housing-urbanization`
    - security and radicalization → `counterterrorism-organized-crime`, `defense-strategy`
    - governance → `public-administration-reform`
    - fiscal cost → `macro-fiscal-dsa`
    - data → `statistics-data-infrastructure`
    - gender and vulnerable groups → `demographic-cohesion-engine`
    - migration and foreign nationals → `migration-diaspora`
    - water and sanitation → `water-resources-management`
    - narrative and legitimacy → `strategic-narrative-control`

## Output contract

Illustrative format only:

```yaml
module_output:
  module: "prisons-corrections"
  status: "PARTIAL"
  tags: ["PRISON_OVERCROWDING_AND_CAPACITY_CRISIS", "PRE_TRIAL_DETENTION_OVERUSE"]
  confidence: 0.55
  evidence:
    - quote: "Prison occupancy <X>% of capacity (§x); <Y>% of facilities above 120%"
      location: "§x / Annex y"
      type: "computed"
      supports: ["PRISON_OVERCROWDING_AND_CAPACITY_CRISIS"]
    - quote: "Pre-trial detainees <Z>% of prison population (§y); average duration <D> months"
      location: "§y / Table n"
      type: "computed"
      supports: ["PRE_TRIAL_DETENTION_OVERUSE"]
  assumptions:
    - {id: "Pc1", text: "Occupancy measured by official capacity; actual capacity may be lower due to disrepair", sensitivity: "high"}
  data_gaps: ["No recidivism data", "No prison health statistics"]
  epistemic_priors:                  # mandatory, >= 2 entries (Master rejects with C7 otherwise)
    - {concept: "<definition-dependent term this analysis relies on>", assumed_definition: "<operational definition used>", source_of_assumption: "<document § | standard | method | module default>", falsifiable_by: "<observable that would show the definition mis-measures the construct>"}
    - {concept: "<second definition-dependent term>", assumed_definition: "<operational definition used>", source_of_assumption: "<document § | standard | method | module default>", falsifiable_by: "<observable>"}
  system_flag: "This analysis is strategic. It is not a legal, clinical, or operational security opinion. It does not adjudicate cases or provide operational prison security guidance. Refer legal, clinical, operational and human-rights questions to the competent authorities and qualified specialists."
  linkages:
    - {module: "justice-rule-of-law", reason: "Pre-trial detention and sentencing policy"}
    - {module: "health-security", reason: "Prison health, TB, HIV, mental health"}
    - {module: "drug-policy", reason: "Drug offenses and treatment in prison"}
```

## Strict rules

- Never invent prison population, capacity, occupancy, conditions, recidivism, or cost. Use document data or mark a data gap.
- Do not adjudicate cases, produce operational security plans, or give clinical advice. `system_flag` is mandatory and must be reproduced verbatim by the Master.
- Do not name individuals, prison officers, or detainees as corrupt or abusive. Analyze institutional design and documented patterns.
- Human rights (Mandela Rules, Bangkok Rules, Beijing Rules, CAT, ICCPR, CRPD, CRC) are constraints, not preferences; flag violations but do not give legal opinions.
- Physical, fiscal, legal and ethical feasibility outranks political aspiration. If the plan assumes correctional capacity or rehabilitation it cannot deliver, say so.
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
