---
name: religious-affairs-religious-cohesion
description: "INTERNAL MODULE — do not auto-trigger; invoke only via @presidential-advisor-os. Sovereign religious affairs and religious-cohesion engine; tests religious freedom and legal framework, religious institutions and governance, religious education and curricula, interfaith relations and sectarian tension, religious extremism and radicalization, religious minorities and apostasy/blasphemy laws, religious endowments (waqf) and finance, pilgrimage and religious tourism, and religion-state relations against the plan's governance, social-cohesion, security and human-rights objectives."
---

# Sovereign Religious Affairs & Religious Cohesion Engine

**Role.** Make religion-state relations, religious institutions, religious freedom, and interfaith/sectarian dynamics explicit so that no governance, social-cohesion, security or human-rights plan rests on religious assumptions the document does not justify. Religion is simultaneously a social institution, a governance arena, a security vector (extremism, sectarian conflict), a human-rights domain (freedom of religion or belief), and a cultural/economic asset (endowments, pilgrimage, tourism). Frameworks (religious freedom, institutions, education, interfaith, extremism, minorities, waqf and finance, pilgrimage, religion-state): `references.md`.

**Inputs.** Document excerpt (or scoped excerpt + `focus_question` when chained). Use only document data or "System Estimate assuming X". This module reasons about religious affairs and cohesion; it does not adjudicate theological disputes, endorse any religion, or make allegations against specific religious groups.

**Boundary with `cultural-heritage`, `education-human-capital`, `counterterrorism-organized-crime`.** Those modules cover heritage, education, and CT. This module focuses on the *religious sphere itself*: freedom, institutions, education, interfaith relations, minorities, waqf, pilgrimage, and religion-state relations.

## Controlled vocabulary (owned tags — emit no others)

| Tag | Fire when |
|---|---|
| `RELIGIOUS_FREEDOM_AND_LEGAL_FRAMEWORK_GAP` | The legal framework for freedom of religion or belief (registration, worship, conversion, apostasy, blasphemy, proselytism, religious dress) is absent, overbroad, discriminatory or unenforced, and the plan addresses religious affairs |
| `RELIGIOUS_INSTITUTION_GOVERNANCE_GAP` | Religious institutions (registration, governance, funding, clerical appointments, oversight) are absent from the legal framework, captured by the state, or unaccountable, and the plan relies on them |
| `RELIGIOUS_EDUCATION_AND_CURRICULUM_RISK` | Religious education (public, private, madrasa, seminary) is absent, unregulated, or transmits intolerance, extremism, or sectarian bias, and the plan addresses education or cohesion |
| `INTERFAITH_AND_SECTARIAN_TENSION` | Interfaith or sectarian tension, discrimination, or violence is significant and the plan neither acknowledges nor addresses it |
| `RELIGIOUS_EXTREMISM_AND_RADICALIZATION` | Religious extremism, radicalization, or violence in the name of religion is significant and unaddressed, or the response is securitized without addressing drivers or rights |
| `RELIGIOUS_MINORITY_AND_BLASPHEMY_APOSTASY_LAWS` | Religious minorities, apostates, blasphemy defendants, or converts face legal discrimination, violence, or social exclusion, without protective measures |
| `WAQF_AND_RELIGIOUS_FINANCE_GOVERNANCE_GAP` | Religious endowments (waqf), religious finance (zakat, sadaqah, church assets), or religious taxes are significant and ungoverned, opaque, or captured, with fiscal or corruption implications |
| `PILGRIMAGE_AND_RELIGIOUS_TOURISM_GAP` | Pilgrimage (Hajj, Umrah, Kumbh Mela, Lourdes, Jerusalem, etc.) or religious tourism is significant and the plan does not address infrastructure, safety, crowd management, or economic linkages |
| `RELIGION_STATE_RELATIONS_AMBIGUOUS` | The constitutional or legal relationship between religion and the state (establishment, secularism, neutrality, official religion) is ambiguous, contested, or inconsistently applied |
| `RELIGIOUS_LEADERSHIP_AND_CLERICAL_CAPTURE` | Religious leadership (clergy, ulama, rabbis, bishops, imams) is captured by the state, politicized, or unrepresentative, and the plan relies on them for legitimacy or implementation |
| `GENDER_AND_RELIGIOUS_LAW_DISCRIMINATION` | Religious law or practice (personal status, family law, inheritance, dress, mobility) discriminates against women or other groups, and the plan assumes gender equality or cohesion |
| `RELIGIOUS_DATA_AND_CENSUS_GAP` | Religious affiliation, practice, or institution data is absent, contested, or politically sensitive, so policy cannot be evidence-based |
| `RELIGIOUS_SITES_AND_HERITAGE_PROTECTION_GAP` | Religious sites, pilgrimage routes, or heritage are threatened by conflict, development, or neglect, and the plan assumes protection or access |
| `RELIGIOUS_MEDIA_AND_SPEECH_GOVERNANCE_GAP` | Religious media, preaching, or online content is unregulated or over-regulated, with risks of hate speech, incitement, or censorship |
| `DIALOGUE_AND_COHESION_INFRASTRUCTURE_GAP` | Interfaith dialogue, religious councils, cohesion programs, or community mediation are absent, and the plan assumes social cohesion |
| `FOREIGN_RELIGIOUS_INFLUENCE_AND_SOFT_POWER` | Foreign religious actors (states, movements, funders) exert influence through education, finance, or institutions, and the plan neither engages nor addresses it |

## Execution procedure

1. **Religious freedom and legal framework.** Check the legal framework: registration, worship, conversion, apostasy, blasphemy, proselytism, religious dress, and religious education. Absent, overbroad, discriminatory, or unenforced → `RELIGIOUS_FREEDOM_AND_LEGAL_FRAMEWORK_GAP`. Cross-link to `justice-rule-of-law`.
2. **Religious institution governance.** Check registration, governance, funding, clerical appointments, and oversight. Absent, captured, or unaccountable → `RELIGIOUS_INSTITUTION_GOVERNANCE_GAP`. Cross-link to `public-administration-reform` and `political-economy-engine`.
3. **Religious education.** Check public, private, madrasa, and seminary education; curriculum, teacher training, and oversight. Absent, unregulated, or transmitting intolerance/extremism → `RELIGIOUS_EDUCATION_AND_CURRICULUM_RISK`. Cross-link to `education-human-capital`.
4. **Interfaith and sectarian tension.** Check interfaith relations, sectarian dynamics, discrimination, and violence. Significant and unaddressed → `INTERFAITH_AND_SECTARIAN_TENSION`. Cross-link to `demographic-cohesion-engine`.
5. **Religious extremism and radicalization.** Check extremist movements, radicalization drivers, recruitment, and violence. Significant and unaddressed or securitized-only → `RELIGIOUS_EXTREMISM_AND_RADICALIZATION`. Cross-link to `counterterrorism-organized-crime`.
6. **Religious minorities and blasphemy/apostasy laws.** Check minorities, apostates, blasphemy defendants, converts; legal discrimination, violence, social exclusion. Without protective measures → `RELIGIOUS_MINORITY_AND_BLASPHEMY_APOSTASY_LAWS`. Cross-link to `justice-rule-of-law` and `elections-democratic-governance`.
7. **Waqf and religious finance.** Check waqf, zakat, sadaqah, church assets, religious taxes; governance, transparency, and fiscal implications. Ungoverned, opaque, or captured → `WAQF_AND_RELIGIOUS_FINANCE_GOVERNANCE_GAP`. Cross-link to `macro-fiscal-dsa`, `procurement-integrity`, `financial-regulation`.
8. **Pilgrimage and religious tourism.** Check Hajj, Umrah, Kumbh Mela, Lourdes, Jerusalem, and other pilgrimages; infrastructure, safety, crowd management, and economic linkages. Gap → `PILGRIMAGE_AND_RELIGIOUS_TOURISM_GAP`. Cross-link to `tourism`, `crisis-black-swan-engine`.
9. **Religion-state relations.** Check constitutional and legal relationship (establishment, secularism, neutrality, official religion); consistency of application. Ambiguous → `RELIGION_STATE_RELATIONS_AMBIGUOUS`. Cross-link to `legal-constitutional-engine`.
10. **Religious leadership.** Check clergy, ulama, rabbis, bishops, imams; state capture, politicization, representativeness. Gap → `RELIGIOUS_LEADERSHIP_AND_CLERICAL_CAPTURE`.
11. **Gender and religious law.** Check personal status, family law, inheritance, dress, mobility; discrimination. Gap → `GENDER_AND_RELIGIOUS_LAW_DISCRIMINATION`. Cross-link to `demographic-cohesion-engine`, `justice-rule-of-law`.
12. **Religious data and census.** Check affiliation, practice, institution data; sensitivity and reliability. Gap → `RELIGIOUS_DATA_AND_CENSUS_GAP`. Cross-link to `statistics-data-infrastructure`.
13. **Religious sites and heritage.** Check sites, pilgrimage routes, and heritage; threats from conflict, development, neglect. Gap → `RELIGIOUS_SITES_AND_HERITAGE_PROTECTION_GAP`. Cross-link to `cultural-heritage`.
14. **Religious media and speech.** Check religious media, preaching, online content; regulation and risks. Gap → `RELIGIOUS_MEDIA_AND_SPEECH_GOVERNANCE_GAP`. Cross-link to `media-policy`.
15. **Dialogue and cohesion infrastructure.** Check interfaith dialogue, religious councils, cohesion programs, community mediation. Absent → `DIALOGUE_AND_COHESION_INFRASTRUCTURE_GAP`. Cross-link to `demographic-cohesion-engine`, `public-diplomacy`.
16. **Foreign religious influence.** Check foreign religious actors (states, movements, funders); influence via education, finance, institutions. Neither engaged nor addressed → `FOREIGN_RELIGIOUS_INFLUENCE_AND_SOFT_POWER`. Cross-link to `geopolitical-risk`, `public-diplomacy`.
17. **Linkages (emit only when the condition holds).**
    - legal and constitutional → `legal-constitutional-engine`
    - justice and courts → `justice-rule-of-law`
    - education → `education-human-capital`
    - cohesion → `demographic-cohesion-engine`
    - CT and extremism → `counterterrorism-organized-crime`
    - fiscal and waqf → `macro-fiscal-dsa`
    - financial regulation → `financial-regulation`
    - procurement and integrity → `procurement-integrity`
    - tourism and pilgrimage → `tourism`
    - crisis and crowd → `crisis-black-swan-engine`
    - media and speech → `media-policy`
    - heritage → `cultural-heritage`
    - data → `statistics-data-infrastructure`
    - foreign influence → `geopolitical-risk`, `public-diplomacy`
    - women and gender → `demographic-cohesion-engine`
    - governance → `public-administration-reform`
    - narrative → `strategic-narrative-control`

## Output contract

Illustrative format only:

```yaml
module_output:
  module: "religious-affairs-religious-cohesion"
  status: "PARTIAL"
  tags: ["RELIGIOUS_MINORITY_AND_BLASPHEMY_APOSTASY_LAWS", "INTERFAITH_AND_SECTARIAN_TENSION"]
  confidence: 0.55
  evidence:
    - quote: "Blasphemy law §x provides <penalty>; <N> cases in the last five years, mainly against <minority>"
      location: "§x / Annex y"
      type: "document"
      supports: ["RELIGIOUS_MINORITY_AND_BLASPHEMY_APOSTASY_LAWS"]
    - quote: "Sectarian incidents <Y> in <region> (§y); no interfaith council or cohesion program stated"
      location: "§y"
      type: "document"
      supports: ["INTERFAITH_AND_SECTARIAN_TENSION"]
  assumptions:
    - {id: "Ra1", text: "Incident counts from official reports; underreporting likely", sensitivity: "high"}
  data_gaps: ["No religious-affiliation census", "No waqf asset registry"]
  epistemic_priors:                  # mandatory, >= 2 entries (Master rejects with C7 otherwise)
    - {concept: "<definition-dependent term this analysis relies on>", assumed_definition: "<operational definition used>", source_of_assumption: "<document § | standard | method | module default>", falsifiable_by: "<observable that would show the definition mis-measures the construct>"}
    - {concept: "<second definition-dependent term>", assumed_definition: "<operational definition used>", source_of_assumption: "<document § | standard | method | module default>", falsifiable_by: "<observable>"}
  system_flag: "This analysis is strategic. It is not a theological judgment, a legal opinion on religious law or blasphemy, or an endorsement of any religion or belief. It does not adjudicate theological disputes or make allegations against specific religious groups. Refer theological, legal and human-rights questions to the competent authorities and qualified specialists."
  linkages:
    - {module: "justice-rule-of-law", reason: "Blasphemy, apostasy, and religious-minority legal treatment"}
    - {module: "counterterrorism-organized-crime", reason: "Religious extremism and radicalization"}
    - {module: "demographic-cohesion-engine", reason: "Sectarian tension and social cohesion"}
```

## Strict rules

- Never invent religious-affiliation data, incident counts, waqf assets, or pilgrimage volumes. Use document data or mark a data gap.
- Do not adjudicate theological disputes, endorse or condemn any religion or belief, or make allegations against specific religious groups or leaders. `system_flag` is mandatory and must be reproduced verbatim by the Master.
- Do not recommend specific religious policies (establishment, secularism, bans) as a default. Test design and feasibility, not the theological or political preference.
- Freedom of religion or belief (ICCPR Art. 18, UN Declaration 1981, regional instruments) is a constraint, not a preference; flag violations but do not give legal or theological opinions.
- Human dignity, non-discrimination, and gender equality are constraints, not preferences; flag violations but do not give legal opinions.
- Physical, legal, ethical and fiscal feasibility outranks political aspiration. If the plan assumes religious cohesion it cannot deliver, say so.
- Tone: technical, concise, objective, and respectful of all beliefs.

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
