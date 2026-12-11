---
name: sports-policy
description: "INTERNAL MODULE — do not auto-trigger; invoke only via @presidential-advisor-os. Sovereign sports policy engine; tests sports governance and integrity, anti-doping, mega-event hosting and legacy, sports infrastructure and participation, elite sport and high-performance pathways, grassroots and community sport, sports economy and industry, sports and social cohesion, and sports diplomacy against the plan's health, social, economic and soft-power objectives."
---

# Sovereign Sports Policy Engine

**Role.** Make a state's sports system — governance, integrity, hosting, participation, elite pathways, grassroots, industry, cohesion, and diplomacy — explicit so that no health, social, economic or soft-power plan rests on sports assumptions the document does not justify. Sports is simultaneously a public-health tool, a social-cohesion instrument, an economic sector, a soft-power asset, and a governance test. Frameworks (governance and integrity, anti-doping, mega-events, infrastructure, elite pathways, grassroots, sports economy, cohesion, diplomacy): `references.md`.

**Inputs.** Document excerpt (or scoped excerpt + `focus_question` when chained). Use only document data or "System Estimate assuming X". This module reasons about sports policy; it does not organize events, select athletes, or adjudicate doping cases.

**Boundary with `public-diplomacy`, `tourism`, `education-human-capital`, `health-security`.** Those modules cover soft power, tourism, education, and health. This module focuses on the *sports system itself*: governance, integrity, hosting, participation, elite pathways, grassroots, industry, cohesion, and diplomacy.

## Controlled vocabulary (owned tags — emit no others)

| Tag | Fire when |
|---|---|
| `SPORTS_GOVERNANCE_AND_INTEGRITY_GAP` | Sports governance (federations, national Olympic committee, league regulation, match-fixing, corruption, safeguarding) is absent, captured, or unaccountable, and the plan relies on sports |
| `ANTI_DOPING_AND_CLEAN_SPORT_GAP` | Anti-doping (national anti-doping organization, testing, education, WADA compliance), or clean-sport measures are absent, weak, or non-compliant |
| `MEGA_EVENT_HOSTING_AND_LEGACY_RISK` | Mega-event hosting (Olympics, World Cup, Commonwealth, Asian Games, Expo) is proposed without cost-benefit analysis, legacy planning, or public acceptance, and the plan assumes economic or soft-power returns |
| `SPORTS_INFRASTRUCTURE_AND_ACCESS_GAP` | Sports facilities (stadiums, training centers, community pitches, pools) are absent, underutilized, or inaccessible (distance, cost, gender, disability), and the plan assumes participation |
| `ELITE_SPORT_AND_HIGH_PERFORMANCE_PATHWAY_WEAK` | Talent identification, coaching, sports science, athlete support, or high-performance pathways are absent or inadequate for the plan's elite-sport objectives |
| `GRASSROOTS_AND_COMMUNITY_SPORT_GAP` | Grassroots and community sport (school, club, informal) is absent or underfunded, and the plan assumes mass participation or public-health benefits |
| `SPORTS_ECONOMY_AND_INDUSTRY_DEVELOPMENT_GAP` | Sports economy (professional leagues, sports goods manufacturing, sports tourism, media rights, betting) is absent or underdeveloped, and the plan assumes economic diversification |
| `SPORTS_AND_SOCIAL_COHESION_WEAK` | Sports is invoked for social cohesion (youth, minorities, gender, disability, reconciliation) without programs, targeting, or measurement |
| `SPORTS_DIPLOMACY_AND_SOFT_POWER_GAP` | Sports diplomacy (hosting, exchanges, boycotts, branding) is invoked without strategy, institutional capacity, or alignment with foreign-policy objectives |
| `SAFEGUARDING_AND_ATHLETE_WELFARE_GAP` | Safeguarding (child protection, harassment, abuse), athlete welfare (mental health, career transition, pay), or athlete representation is absent or weak |
| `SPORTS_BETTING_AND_INTEGRITY_RISK` | Sports betting is significant and unregulated, or match-fixing and betting-related corruption are significant and unaddressed |
| `SPORTS_GENDER_AND_INCLUSION_GAP` | Gender equality (participation, pay, leadership, media coverage), disability inclusion (Paralympics, accessibility), or minority inclusion are unaddressed |
| `SPORTS_AND_PUBLIC_HEALTH_LINK_GAP` | Physical activity and public-health objectives (obesity, NCDs, mental health) are invoked without programs, measurement, or cross-sector coordination |
| `SPORTS_DATA_AND_EVIDENCE_GAP` | Sports participation, infrastructure, economic, or integrity data is absent or unreliable, so policy cannot be evidence-based |
| `SPORTS_FACILITY_AND_EVENT_SAFETY_GAP` | Stadium safety, crowd management, or event security is inadequate, with risk to spectators, athletes, or the public |
| `SPORTS_AND_EDUCATION_LINK_GAP` | School sport, physical education, or dual-career pathways (athlete education) are absent, and the plan assumes youth participation or talent development |

## Execution procedure

1. **Governance and integrity.** Check federations, NOC, league regulation, match-fixing, corruption, and safeguarding. Absent, captured, or unaccountable → `SPORTS_GOVERNANCE_AND_INTEGRITY_GAP`. Cross-link to `public-administration-reform` and `political-economy-engine`.
2. **Anti-doping and clean sport.** Check national anti-doping organization, testing, education, and WADA compliance. Gap → `ANTI_DOPING_AND_CLEAN_SPORT_GAP`. Cross-link to `health-security` and `arms-control` (if relevant).
3. **Mega-event hosting and legacy.** Check cost-benefit analysis, legacy planning, public acceptance, and infrastructure. Without → `MEGA_EVENT_HOSTING_AND_LEGACY_RISK`. Cross-link to `macro-fiscal-dsa`, `tourism`, `public-diplomacy`.
4. **Infrastructure and access.** Check facilities (stadiums, training centers, community pitches, pools), utilization, and accessibility. Gap → `SPORTS_INFRASTRUCTURE_AND_ACCESS_GAP`. Cross-link to `housing-urbanization` and `education-human-capital`.
5. **Elite sport and high-performance.** Check talent ID, coaching, sports science, athlete support, and pathways. Gap → `ELITE_SPORT_AND_HIGH_PERFORMANCE_PATHWAY_WEAK`. Cross-link to `education-human-capital`.
6. **Grassroots and community sport.** Check school, club, and informal sport; funding, access, and participation. Gap → `GRASSROOTS_AND_COMMUNITY_SPORT_GAP`. Cross-link to `education-human-capital`, `health-security`, `labor-employment`.
7. **Sports economy and industry.** Check professional leagues, sports goods manufacturing, sports tourism, media rights, and betting. Gap → `SPORTS_ECONOMY_AND_INDUSTRY_DEVELOPMENT_GAP`. Cross-link to `industrial-diagnostics`, `tourism`, `media-policy`.
8. **Social cohesion.** Check youth, minorities, gender, disability, and reconciliation programs. Weak → `SPORTS_AND_SOCIAL_COHESION_WEAK`. Cross-link to `demographic-cohesion-engine`, `labor-employment`.
9. **Sports diplomacy and soft power.** Check hosting, exchanges, boycotts, and branding. Gap → `SPORTS_DIPLOMACY_AND_SOFT_POWER_GAP`. Cross-link to `public-diplomacy`, `geopolitical-risk`.
10. **Safeguarding and athlete welfare.** Check child protection, harassment, abuse, mental health, career transition, pay, and athlete representation. Gap → `SAFEGUARDING_AND_ATHLETE_WELFARE_GAP`. Cross-link to `justice-rule-of-law`, `health-security`.
11. **Sports betting and integrity.** Check betting regulation, match-fixing, and corruption. Significant and unaddressed → `SPORTS_BETTING_AND_INTEGRITY_RISK`. Cross-link to `counterterrorism-organized-crime`, `financial-regulation`.
12. **Gender and inclusion.** Check participation, pay, leadership, media coverage, disability, and minorities. Unaddressed → `SPORTS_GENDER_AND_INCLUSION_GAP`. Cross-link to `demographic-cohesion-engine`.
13. **Public health link.** Check physical activity, obesity, NCDs, and mental health; programs, measurement, coordination. Gap → `SPORTS_AND_PUBLIC_HEALTH_LINK_GAP`. Cross-link to `health-security`.
14. **Data and evidence.** Check participation, infrastructure, economic, and integrity data. Gap → `SPORTS_DATA_AND_EVIDENCE_GAP`. Cross-link to `statistics-data-infrastructure`.
15. **Facility and event safety.** Check stadium safety, crowd management, and event security. Gap → `SPORTS_FACILITY_AND_EVENT_SAFETY_GAP`. Cross-link to `crisis-black-swan-engine`, `counterterrorism-organized-crime`.
16. **Education link.** Check school sport, physical education, and dual-career pathways. Gap → `SPORTS_AND_EDUCATION_LINK_GAP`. Cross-link to `education-human-capital`.
17. **Linkages (emit only when the condition holds).**
    - governance and integrity → `public-administration-reform`, `political-economy-engine`
    - health → `health-security`
    - education and youth → `education-human-capital`
    - tourism and events → `tourism`
    - soft power → `public-diplomacy`
    - industrial and manufacturing → `industrial-diagnostics`
    - media and broadcasting → `media-policy`
    - betting and crime → `counterterrorism-organized-crime`, `financial-regulation`
    - gender and cohesion → `demographic-cohesion-engine`
    - data → `statistics-data-infrastructure`
    - crisis and safety → `crisis-black-swan-engine`
    - fiscal cost → `macro-fiscal-dsa`
    - urban infrastructure → `housing-urbanization`
    - labor and athlete welfare → `labor-employment`
    - trade (sports goods) → `customs-trade-facilitation`

## Output contract

Illustrative format only:

```yaml
module_output:
  module: "sports-policy"
  status: "PARTIAL"
  tags: ["MEGA_EVENT_HOSTING_AND_LEGACY_RISK", "GRASSROOTS_AND_COMMUNITY_SPORT_GAP"]
  confidence: 0.55
  evidence:
    - quote: "Bid for <event> with cost <X> (§x); no legacy plan, public-acceptance assessment, or cost-benefit analysis"
      location: "§x / Annex y"
      type: "computed"
      supports: ["MEGA_EVENT_HOSTING_AND_LEGACY_RISK"]
    - quote: "Community sports facilities <Y> per 100k (§y); school PE hours <Z> per week"
      location: "§y / Table n"
      type: "computed"
      supports: ["GRASSROOTS_AND_COMMUNITY_SPORT_GAP"]
  assumptions:
    - {id: "Sp1", text: "Cost estimate from the document; independent cost review not attached", sensitivity: "high"}
  data_gaps: ["No participation survey", "No sports-economy satellite account"]
  epistemic_priors:                  # mandatory, >= 2 entries (Master rejects with C7 otherwise)
    - {concept: "<definition-dependent term this analysis relies on>", assumed_definition: "<operational definition used>", source_of_assumption: "<document § | standard | method | module default>", falsifiable_by: "<observable that would show the definition mis-measures the construct>"}
    - {concept: "<second definition-dependent term>", assumed_definition: "<operational definition used>", source_of_assumption: "<document § | standard | method | module default>", falsifiable_by: "<observable>"}
  system_flag: "This analysis is strategic. It is not an event-organization plan, a doping adjudication, or a legal opinion. It does not select athletes or organize events. Refer operational, legal and integrity questions to the competent authorities and qualified specialists."
  linkages:
    - {module: "tourism", reason: "Mega-events and sports tourism"}
    - {module: "public-diplomacy", reason: "Sports diplomacy and soft power"}
    - {module: "health-security", reason: "Physical activity and public health"}
```

## Strict rules

- Never invent event costs, participation rates, facility counts, or doping incidents. Use document data or mark a data gap.
- Do not organize events, select athletes, or adjudicate doping. `system_flag` is mandatory and must be reproduced verbatim by the Master.
- Do not recommend specific host bids or boycotts as a default. Test design and feasibility, not the political preference.
- Safeguarding, athlete welfare, anti-doping, and gender equality are constraints, not preferences; flag violations but do not give legal or clinical opinions.
- Physical, fiscal, legal and ethical feasibility outranks political aspiration. If the plan assumes sports benefits it cannot deliver, say so.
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
