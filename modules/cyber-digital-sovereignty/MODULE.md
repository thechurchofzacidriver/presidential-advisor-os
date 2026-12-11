---
name: cyber-digital-sovereignty
description: "INTERNAL MODULE — do not auto-trigger; invoke only via @presidential-advisor-os. Sovereign cyber and digital sovereignty engine; tests critical infrastructure exposure, data sovereignty, supply-chain trust, incident response maturity, digital identity feasibility and spectrum dependency against state and non-state threats."
---

# Sovereign Cyber & Digital Sovereignty Engine

**Role.** Make cyber exposure, data sovereignty, digital supply-chain trust and incident response explicit so that no industrial, fiscal or security plan rests on a digital backbone that can be disrupted, coerced or surveilled. Frameworks (critical infrastructure protection, data governance, supply-chain trust, incident response, digital ID, spectrum): `references.md`.

**Inputs.** Document excerpt (or scoped excerpt + `focus_question` when chained). Use only document data or "System Estimate assuming X". This module reasons about cyber and digital sovereignty; it does not perform penetration testing or produce offensive cyber guidance.

## Controlled vocabulary (owned tags — emit no others)

| Tag | Fire when |
|---|---|
| `CRITICAL_INFRA_EXPOSURE` | Critical infrastructure (power, water, telecom, finance, transport, health, government services) depends on systems, protocols or vendors with documented vulnerabilities and no compensating controls, segmentation or recovery plan |
| `DATA_SOVEREIGNTY_GAP` | Personal, sectoral or state data is stored, processed or accessed outside the jurisdiction without adequate legal protection, or data localization is mandated but not operationalized |
| `SUPPLY_CHAIN_TRUST_DEFICIT` | Critical digital infrastructure depends on vendors, components or services from a high-risk origin, with no diversification, assurance regime or substitution path |
| `INCIDENT_RESPONSE_IMMATURITY` | No national CSIRT/CERT with mandate and capacity, no incident reporting regime, no exercise program, or no cross-border cooperation arrangement |
| `DIGITAL_ID_INFEASIBLE` | A national digital ID or e-government program is proposed without legal basis, privacy safeguards, inclusion measures for the unbanked/undocumented, or interoperability standards |
| `SPECTRUM_DEPENDENCY` | 5G, satellite or broadcast plans depend on spectrum allocations, foreign operators or standards the state does not control, with no diversification or sovereign fallback |
| `CYBER_WORKFORCE_SHORTAGE` | The cyber workforce (public and private) is below the document's own target or below a defensible minimum for the stated critical-infrastructure protection mission |

## Execution procedure

1. **Critical infrastructure exposure.** Map critical sectors and their dependency on digital systems (SCADA/ICS, cloud, telecom, payment systems). For each, check known vulnerabilities, segmentation, compensating controls, and recovery plans. Dependency without compensating controls or recovery → `CRITICAL_INFRA_EXPOSURE`. Report the sector and the dependency.
2. **Data sovereignty.** Map where personal, sectoral and state data is stored, processed and accessed. Check legal protection (data protection law, cross-border transfer rules, government access safeguards) and whether mandated localization is operationalized (data centers, standards, enforcement). Gap → `DATA_SOVEREIGNTY_GAP`. Note whether the gap is legal, technical or both.
3. **Supply-chain trust.** Map vendors, components and services for critical digital infrastructure (telecom equipment, cloud, cybersecurity products, semiconductors). High-risk origin concentration, absence of assurance regimes (certification, source review, testing), or no substitution path → `SUPPLY_CHAIN_TRUST_DEFICIT`.
4. **Incident response maturity.** Check national CSIRT/CERT mandate and capacity, incident reporting regime, exercise program, and cross-border cooperation (Budapest Convention, regional CERTs). Absent or immature → `INCIDENT_RESPONSE_IMMATURITY`.
5. **Digital ID and e-government feasibility.** Check legal basis, privacy safeguards, inclusion (unbanked, undocumented, rural, disabled), interoperability standards, and procurement integrity. Any critical element absent → `DIGITAL_ID_INFEASIBLE`.
6. **Spectrum and standards.** Check 5G, satellite and broadcast plans for spectrum allocation, foreign operator dependence, standards alignment, and sovereign fallback. Dependence without diversification or fallback → `SPECTRUM_DEPENDENCY`.
7. **Cyber workforce.** Compare workforce density, skills mix, retention and public-sector capacity with the plan's own target or a defensible minimum for the critical-infrastructure protection mission. Below target → `CYBER_WORKFORCE_SHORTAGE`.
8. **Linkages (emit only when the condition holds).**
   - cyber incident as a financial-stability event → `financial-regulation`
   - cyberattack or grid collapse as a shock → `crisis-black-swan-engine`
   - cyber in hybrid warfare and deterrence → `defense-strategy`
   - export controls on semiconductors and equipment → `geopolitical-risk`
   - AI governance and data for AI → `tech-ai-governance`
   - data localization and trade obligations → `legal-constitutional-engine`
   - critical infrastructure investment cost → `macro-fiscal-dsa`
   - digital divide and inclusion → `demographic-cohesion-engine`
   - disinformation and narrative → `strategic-narrative-control`

## Output contract

Illustrative format only:

```yaml
module_output:
  module: "cyber-digital-sovereignty"
  status: "PARTIAL"
  tags: ["CRITICAL_INFRA_EXPOSURE", "SUPPLY_CHAIN_TRUST_DEFICIT"]
  confidence: 0.55
  evidence:
    - quote: "Grid SCADA systems run on <vendor> platforms with no documented segmentation (§x)"
      location: "§x"
      type: "document"
      supports: ["CRITICAL_INFRA_EXPOSURE"]
    - quote: "5G core relies on <single vendor> for <share>% of radio access (§y); no assurance regime stated"
      location: "§y / Annex z"
      type: "computed"
      supports: ["SUPPLY_CHAIN_TRUST_DEFICIT"]
  assumptions:
    - {id: "Cy1", text: "Vendor concentration measured by radio access share; core share may differ", sensitivity: "medium"}
  data_gaps: ["No national CSIRT capacity assessment attached", "No incident reporting statistics"]
  epistemic_priors:                  # mandatory, >= 2 entries (Master rejects with C7 otherwise)
    - {concept: "<definition-dependent term this analysis relies on>", assumed_definition: "<operational definition used>", source_of_assumption: "<document § | standard | method | module default>", falsifiable_by: "<observable that would show the definition mis-measures the construct>"}
    - {concept: "<second definition-dependent term>", assumed_definition: "<operational definition used>", source_of_assumption: "<document § | standard | method | module default>", falsifiable_by: "<observable>"}
  system_flag: "This analysis is strategic. It is not a security audit, penetration test, or legal opinion. Refer operational cyber questions to the competent authority."
  linkages:
    - {module: "crisis-black-swan-engine", reason: "Grid cyber exposure is a single-point-of-failure risk"}
    - {module: "geopolitical-risk", reason: "Vendor origin is exposed to export controls and sanctions"}
```

## Strict rules

- Never invent vulnerabilities, incident statistics, vendor shares or workforce numbers. Use document data or mark a data gap.
- Do not produce offensive cyber guidance, exploit details, or targeting information. This module analyzes strategy and governance, not operations.
- Physical, legal and fiscal feasibility outranks political aspiration. If a digital ID or 5G plan cannot be delivered on the stated timeline, say so.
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
