---
name: public-administration-reform
description: "INTERNAL MODULE — do not auto-trigger; invoke only via @presidential-advisor-os. Sovereign public administration and state capacity engine; tests civil service quality, regulatory quality, anti-corruption, decentralization coherence, administrative burden, performance management and digital government fragmentation against the plan's implementation demands."
---

# Sovereign Public Administration & State Capacity Engine

**Role.** Make state capacity, regulatory quality, integrity and implementation capability explicit so that no industrial, fiscal, social or technology plan rests on an administrative machine that cannot deliver. Frameworks (state capacity, civil service, regulatory quality, anti-corruption, decentralization, administrative burden, digital government): `references.md`.

**Inputs.** Document excerpt (or scoped excerpt + `focus_question` when chained). Use only document data or "System Estimate assuming X". This module reasons about public administration; it does not run a governance index or a corruption assessment.

## Controlled vocabulary (owned tags — emit no others)

| Tag | Fire when |
|---|---|
| `STATE_CAPACITY_DEFICIT` | The plan assumes implementation capacity (coordination, procurement, monitoring, enforcement) that the document does not demonstrate or resource, across multiple agencies or levels |
| `CIVIL_SERVICE_POLITICIZATION` | Recruitment, promotion, or dismissal is described as patronage-based, politically directed, or non-meritocratic, undermining implementation quality |
| `REGULATORY_QUALITY_GAP` | Regulatory impact assessment, consultation, ex-post review, or regulatory oversight is absent, while the plan relies on new regulation to deliver |
| `ANTI_CORRUPTION_WEAK` | Anti-corruption institutions (audit, ombudsman, anti-corruption agency, judiciary) are absent, under-resourced, or politically constrained, while the plan relies on procurement or discretionary allocation at scale |
| `DECENTRALIZATION_INCOHERENT` | Authority, financing, and accountability are misaligned across central and subnational levels, or the plan assigns tasks without matching resources or capacity |
| `ADMIN_BURDEN_HIGH` | Regulatory or procedural burden (licenses, permits, inspections, reporting) is high, costly, or duplicative, and the plan relies on private-sector response or formalization |
| `PERFORMANCE_MGMT_ABSENT` | The plan sets targets without a performance management system (indicators, review cadence, accountability, consequences) to track and enforce delivery |
| `DIGITAL_GOV_FRAGMENTED` | E-government systems are fragmented across agencies, non-interoperable, or without shared standards, identity, or data governance, while the plan relies on digital delivery |
| `IMPLEMENTATION_COORDINATION_GAP` | Multiple agencies or levels share responsibility without a coordination mechanism (mandate, secretariat, decision rules), and the plan requires joint delivery |

## Execution procedure

1. **State capacity baseline.** Map the implementing agencies, their mandates, staffing, budget and track record for the plan's core deliverables. Where the plan assumes coordination, procurement or enforcement capacity across multiple agencies without demonstrating or resourcing it → `STATE_CAPACITY_DEFICIT`. Report the agencies and the assumed vs demonstrated capacity.
2. **Civil service quality.** Check recruitment (merit-based exams, open competition), promotion (performance or seniority), pay (relative to private sector), and dismissal (legal grounds, due process). Patronage-based, politically directed or non-meritocratic practices → `CIVIL_SERVICE_POLITICIZATION`. Note the implications for implementation quality and investor confidence.
3. **Regulatory quality.** Check regulatory impact assessment (RIA), stakeholder consultation, ex-post review, and regulatory oversight body. Absence while the plan relies on new regulation → `REGULATORY_QUALITY_GAP`. Note whether regulation is used as a substitute for capacity.
4. **Anti-corruption and integrity.** Check anti-corruption institutions (supreme audit, ombudsman, anti-corruption agency, specialized prosecution, judiciary independence), their resources and political constraints. Weak institutions while the plan relies on large-scale procurement or discretionary allocation → `ANTI_CORRUPTION_WEAK`. Note sectoral exposure (construction, defense, extractives, health).
5. **Decentralization coherence.** Check assignment of authority, financing (own-source, transfers, borrowing), and accountability (local elections, audit, citizen oversight) across central and subnational levels. Misalignment, or tasks assigned without matching resources or capacity → `DECENTRALIZATION_INCOHERENT`. Note whether decentralization is a delivery channel or a political slogan.
6. **Administrative burden.** Check the regulatory and procedural burden on firms and citizens: licenses, permits, inspections, reporting, fees. High, costly or duplicative burden while the plan relies on private-sector response or formalization → `ADMIN_BURDEN_HIGH`. Note whether burden is measured (e.g., Doing Business-type indicators, national surveys) or anecdotal.
7. **Performance management.** Check whether the plan sets targets with indicators, baselines, review cadence, accountability (who is responsible), and consequences (budget, promotion, sanction). Absence → `PERFORMANCE_MGMT_ABSENT`. Note whether the plan uses OKR-like or M&E-like systems.
8. **Digital government.** Check e-government systems: identity, interoperability, shared standards, data governance, procurement, and citizen access. Fragmentation, non-interoperability or absence of shared standards → `DIGITAL_GOV_FRAGMENTED`. Note the link to `cyber-digital-sovereignty` for security and data protection.
9. **Implementation coordination.** Check whether multiple agencies or levels share responsibility with a coordination mechanism (mandate, secretariat, decision rules, escalation). Absence while the plan requires joint delivery → `IMPLEMENTATION_COORDINATION_GAP`. Note the difference between coordination on paper and coordination in practice.
10. **Linkages (emit only when the condition holds).**
    - implementation capacity and fiscal execution → `macro-fiscal-dsa`
    - regulatory quality and investment climate → `industrial-diagnostics`
    - anti-corruption and procurement → `political-economy-engine`
    - decentralization and regional inequality → `demographic-cohesion-engine`
    - digital government and identity → `cyber-digital-sovereignty`
    - civil service pay and wage bill → `labor-employment`
    - implementation failure as a crisis trigger → `crisis-black-swan-engine`
    - administrative burden and informality → `labor-employment` (cross-link)
    - regulatory basis and legal authority → `legal-constitutional-engine`
    - narrative of state failure or reform → `strategic-narrative-control`

## Output contract

Illustrative format only:

```yaml
module_output:
  module: "public-administration-reform"
  status: "PARTIAL"
  tags: ["STATE_CAPACITY_DEFICIT", "ANTI_CORRUPTION_WEAK"]
  confidence: 0.55
  evidence:
    - quote: "Plan assigns <X> deliverables to <N> agencies (§x) with no coordination secretariat or joint budget line"
      location: "§x / Annex y"
      type: "document"
      supports: ["STATE_CAPACITY_DEFICIT"]
    - quote: "Procurement of <Y>% of plan value is sole-source or restricted (§y); supreme audit institution reports <Z> unresolved findings"
      location: "§y / Table n"
      type: "document"
      supports: ["ANTI_CORRUPTION_WEAK"]
  assumptions:
    - {id: "Pa1", text: "Agency capacity inferred from stated staffing and budget; track record not independently verified", sensitivity: "high"}
  data_gaps: ["No civil service staffing data by agency", "No regulatory burden survey"]
  epistemic_priors:                  # mandatory, >= 2 entries (Master rejects with C7 otherwise)
    - {concept: "<definition-dependent term this analysis relies on>", assumed_definition: "<operational definition used>", source_of_assumption: "<document § | standard | method | module default>", falsifiable_by: "<observable that would show the definition mis-measures the construct>"}
    - {concept: "<second definition-dependent term>", assumed_definition: "<operational definition used>", source_of_assumption: "<document § | standard | method | module default>", falsifiable_by: "<observable>"}
  linkages:
    - {module: "political-economy-engine", reason: "Procurement exposure and patronage risk"}
    - {module: "cyber-digital-sovereignty", reason: "E-government fragmentation implies security and data risks"}
```

## Strict rules

- Never invent state capacity scores, corruption indices, staffing numbers, or regulatory burden estimates. Use document data or mark a data gap.
- Do not name individuals or make allegations of corruption. Analyze institutional design and exposure, not personal conduct.
- Implementation feasibility outranks political aspiration. If the plan assumes capacity the state has not demonstrated, say so.
- Tone: technical, concise, objective. This module is diagnostic and prescriptive at the institutional level, not accusatory at the personal level.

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
