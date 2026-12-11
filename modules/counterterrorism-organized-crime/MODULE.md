---
name: counterterrorism-organized-crime
description: "INTERNAL MODULE — do not auto-trigger; invoke only via @presidential-advisor-os. Sovereign counterterrorism and organized-crime engine; tests terrorist threat assessment, counterterrorism legal framework, financing and AML/CFT, intelligence and law-enforcement capacity, border and travel security, radicalization and CVE, organized-crime markets (narcotics, trafficking, extortion, wildlife, counterfeit), and criminal-justice response against the plan's security, governance, financial and social objectives."
---

# Sovereign Counterterrorism & Organized-Crime Engine

**Role.** Make the terrorist and organized-crime threats and the state's response explicit so that no security, governance, financial or social plan rests on assumptions about these threats the document does not justify. CT and OC are simultaneously security, law-enforcement, financial, human-rights and development issues. Frameworks (threat assessment, CT legal framework, financing/AML-CFT, intelligence and law enforcement, border security, radicalization/CVE, OC markets, criminal justice): `references.md`.

**Inputs.** Document excerpt (or scoped excerpt + `focus_question` when chained). Use only document data or "System Estimate assuming X". This module reasons about CT/OC policy; it does not produce operational plans, targeting packages or intelligence assessments on specific groups.

## Controlled vocabulary (owned tags — emit no others)

| Tag | Fire when |
|---|---|
| `TERRORIST_THREAT_UNDERASSESSED` | The plan addresses security but does not assess the terrorist threat (actors, capabilities, intent, targets) or assumes a threat level inconsistent with available evidence |
| `CT_LEGAL_FRAMEWORK_WEAK` | CT legislation, definition of terrorism, procedural safeguards, or judicial oversight are absent, overbroad or inconsistent with human-rights obligations, exposing the state to abuse and legitimacy loss |
| `CT_FINANCING_AND_AML_GAP` | Terrorist-financing prevention, AML/CFT regime (FATF standards), financial-intelligence unit, or asset-freezing mechanisms are absent, weak or unenforced |
| `INTELLIGENCE_AND_LE_CAPACITY_WEAK` | Intelligence services, police (counterterrorism units, investigation), forensics or coordination are absent, under-resourced or politicized, so the plan's security objectives cannot be met |
| `BORDER_AND_TRAVEL_SECURITY_GAP` | Border controls, watchlists, travel-document security (API/PNR), or international cooperation on foreign fighters are absent or fragmented, while the plan assumes border security |
| `RADICALIZATION_AND_CVE_WEAK` | Radicalization drivers and prevention (CVE) are unaddressed, or CVE is reduced to securitized messaging without community engagement, education or reintegration |
| `ORGANIZED_CRIME_MARKET_UNMAPPED` | Organized-crime markets (narcotics, human trafficking, migrant smuggling, extortion, wildlife, counterfeit, cyber-enabled fraud, illegal mining) are significant and the plan neither maps nor addresses them |
| `OC_AND_STATE_CAPTURE_RISK` | Organized crime has penetrated the state (police, customs, judiciary, politics, procurement), and the plan does not address state capture or integrity |
| `CRIMINAL_JUSTICE_RESPONSE_WEAK` | Investigation, prosecution, conviction, asset recovery, or witness protection for terrorism and organized crime are weak, so enforcement is symbolic |
| `ASSET_RECOVERY_AND_SANCTIONS_GAP` | Confiscation of criminal assets, asset-recovery cooperation, or targeted financial sanctions (UNSCR 1267, 1373) are absent or unenforced |
| `HUMAN_RIGHTS_AND_CT_EXCESS_RISK` | The CT framework permits arbitrary detention, torture, unfair trial, or disproportionate restrictions, creating legitimacy and human-rights exposure |
| `INTERNATIONAL_COOPERATION_GAP` | The plan assumes international cooperation (extradition, MLA, Interpol, regional bodies), but treaties, channels, or trust are absent or weak |
| `PREVENTION_AND_REINTEGRATION_GAP` | Prevention (for terrorism and OC) is reduced to enforcement; reintegration, deradicalization, disengagement, or exit programs for low-level offenders are absent |
| `NEXUS_TERRORISM_OC` | Terrorist and organized-crime groups cooperate (financing, logistics, protection), and the plan treats them as separate threats without a nexus analysis |
| `NARRATIVE_AND_STRATEGIC_COMMUNICATION_WEAK` | The plan lacks a strategic communication or counter-narrative component, or relies on state media without credibility |

## Execution procedure

1. **Threat assessment.** Check whether the plan assesses the terrorist threat: actors (domestic, foreign, lone-actor), capabilities (weapons, explosives, cyber), intent, and targets. Under-assessment or inconsistency with available evidence → `TERRORIST_THREAT_UNDERASSESSED`.
2. **CT legal framework.** Check CT legislation, definition of terrorism (narrow, precise, consistent with international standards), procedural safeguards (detention, fair trial), judicial oversight, and sunset clauses. Weak, overbroad or inconsistent → `CT_LEGAL_FRAMEWORK_WEAK`. Cross-link to `justice-rule-of-law`.
3. **CT financing and AML/CFT.** Check FATF compliance: criminalization, FIU, customer due diligence, reporting, asset freezing (UNSCR 1267, 1373), targeted financial sanctions, and international cooperation. Gap → `CT_FINANCING_AND_AML_GAP`. Cross-link to `financial-regulation` and `offensive-sanctions-design`.
4. **Intelligence and law enforcement.** Check intelligence services (mandate, oversight, capacity), police CT units, forensics, and coordination. Weak or politicized → `INTELLIGENCE_AND_LE_CAPACITY_WEAK`.
5. **Border and travel security.** Check border controls, watchlists, API/PNR, travel-document security, and international cooperation (foreign fighters, Interpol, regional). Gap → `BORDER_AND_TRAVEL_SECURITY_GAP`. Cross-link to `migration-diaspora` and `customs-trade-facilitation`.
6. **Radicalization and CVE.** Check drivers (ideology, grievance, social exclusion, online), prevention programs (education, community engagement, counter-narrative), and reintegration. Weak or securitized-only → `RADICALIZATION_AND_CVE_WEAK`.
7. **Organized-crime markets.** Map markets: narcotics, human trafficking, migrant smuggling, extortion, wildlife, counterfeit, cyber-enabled fraud, illegal mining, illegal logging, arms trafficking. Unmapped → `ORGANIZED_CRIME_MARKET_UNMAPPED`. Cross-link to `critical-minerals-mining`, `maritime-ocean-policy`, `customs-trade-facilitation`, `health-security`.
8. **State capture.** Check penetration of police, customs, judiciary, politics, procurement. Unaddressed → `OC_AND_STATE_CAPTURE_RISK`. Cross-link to `political-economy-engine` and `procurement-integrity`.
9. **Criminal justice response.** Check investigation, prosecution, conviction, asset recovery, and witness protection. Weak → `CRIMINAL_JUSTICE_RESPONSE_WEAK`. Cross-link to `justice-rule-of-law`.
10. **Asset recovery and sanctions.** Check confiscation laws, asset-recovery offices, international cooperation (StAR, Camden), and targeted financial sanctions (UNSCR 1267, 1373). Gap → `ASSET_RECOVERY_AND_SANCTIONS_GAP`.
11. **Human rights and CT excess.** Check arbitrary detention, torture, unfair trial, disproportionate restrictions, and oversight. Excess → `HUMAN_RIGHTS_AND_CT_EXCESS_RISK`. Cross-link to `justice-rule-of-law` and `public-diplomacy`.
12. **International cooperation.** Check extradition treaties, mutual legal assistance, Interpol, regional bodies (Afripol, Europol, ASEANAPOL, GCCPOL). Gap → `INTERNATIONAL_COOPERATION_GAP`.
13. **Prevention and reintegration.** Check prevention beyond enforcement: reintegration, deradicalization, disengagement, exit programs. Gap → `PREVENTION_AND_REINTEGRATION_GAP`.
14. **Nexus terrorism-OC.** Check cooperation between terrorist and OC groups (financing, logistics, protection, personnel). Treated as separate → `NEXUS_TERRORISM_OC`. This is increasingly central (e.g., Sahel, Afghanistan, Latin America).
15. **Narrative and strategic communication.** Check counter-narrative, strategic communication, and credibility. Weak → `NARRATIVE_AND_STRATEGIC_COMMUNICATION_WEAK`. Cross-link to `strategic-narrative-control` and `public-diplomacy`.
16. **Linkages (emit only when the condition holds).**
    - justice system and human rights → `justice-rule-of-law`
    - financial system and AML → `financial-regulation`
    - sanctions and terrorist financing → `offensive-sanctions-design`, `geopolitical-risk`
    - border and migration → `migration-diaspora`, `customs-trade-facilitation`
    - defense and security → `defense-strategy`
    - cyber and digital → `cyber-digital-sovereignty`
    - organized crime and state capture → `political-economy-engine`, `procurement-integrity`
    - narcotics and health → `health-security`
    - wildlife and illicit trade → `customs-trade-facilitation`
    - illegal mining → `critical-minerals-mining`
    - maritime crime → `maritime-ocean-policy`
    - narrative and radicalization → `strategic-narrative-control`, `public-diplomacy`
    - crisis and terrorism → `crisis-black-swan-engine`
    - social and economic drivers → `labor-employment`, `demographic-cohesion-engine`
    - arms and weapons → `arms-control`

## Output contract

Illustrative format only:

```yaml
module_output:
  module: "counterterrorism-organized-crime"
  status: "PARTIAL"
  tags: ["CT_FINANCING_AND_AML_GAP", "ORGANIZED_CRIME_MARKET_UNMAPPED"]
  confidence: 0.55
  evidence:
    - quote: "Plan addresses terrorism (§x) without mentioning AML/CFT, FIU or asset-freezing regime"
      location: "§x"
      type: "document"
      supports: ["CT_FINANCING_AND_AML_GAP"]
    - quote: "Narcotics trafficking <share>% of <route> (§y); no mapping of OC markets or state capture risk"
      location: "§y / Annex z"
      type: "computed"
      supports: ["ORGANIZED_CRIME_MARKET_UNMAPPED"]
  assumptions:
    - {id: "Co1", text: "Threat level inferred from document framing; classified assessment not attached", sensitivity: "high"}
  data_gaps: ["No FATF Mutual Evaluation Report attached", "No organized-crime threat assessment"]
  epistemic_priors:                  # mandatory, >= 2 entries (Master rejects with C7 otherwise)
    - {concept: "<definition-dependent term this analysis relies on>", assumed_definition: "<operational definition used>", source_of_assumption: "<document § | standard | method | module default>", falsifiable_by: "<observable that would show the definition mis-measures the construct>"}
    - {concept: "<second definition-dependent term>", assumed_definition: "<operational definition used>", source_of_assumption: "<document § | standard | method | module default>", falsifiable_by: "<observable>"}
  system_flag: "This analysis is strategic. It is not an intelligence assessment, an operational plan, a targeting package, or a legal opinion. It does not identify or accuse specific persons or groups. Refer specific threat assessments, operations and legal questions to the competent authorities."
  linkages:
    - {module: "financial-regulation", reason: "AML/CFT and terrorist financing"}
    - {module: "justice-rule-of-law", reason: "CT legal framework and criminal-justice response"}
    - {module: "political-economy-engine", reason: "State capture by organized crime"}
```

## Strict rules

- Never invent threat levels, attack incidents, organized-crime revenues, or AML/CFT findings. Use document data or mark a data gap.
- Do not identify, accuse, or profile specific individuals or groups. Analyze institutional design, market structure and documented patterns.
- Do not produce operational plans, targeting packages, or intelligence assessments on specific groups. Refer operational and intelligence questions to the competent authorities.
- Human rights and due process (ICCPR, CAT, ECHR and regional instruments) are constraints, not preferences; flag excess but do not give legal opinions.
- Physical, legal, human-rights and institutional feasibility outranks political aspiration. If the plan assumes security it cannot deliver, say so.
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
