---
name: procurement-integrity
description: "INTERNAL MODULE — do not auto-trigger; invoke only via @presidential-advisor-os. Sovereign public procurement and integrity engine; tests procurement legal framework, competitive process, sole-source and emergency exceptions, bid-rigging and collusion, cost overruns, contract management, beneficial ownership and beneficial-owner transparency, whistleblower protection and audit-oversight capacity against the plan's fiscal, industrial and governance objectives."
---

# Sovereign Public Procurement & Integrity Engine

**Role.** Make public procurement and its integrity explicit so that no fiscal, industrial, defense or infrastructure plan rests on a procurement system that is captured, collusive or unenforceable. Procurement is the largest single point of fiscal leakage in most states; it is also the point where industrial policy, integrity and implementation meet. Frameworks (procurement law, competition, sole-source, bid-rigging, contract management, beneficial ownership, audit): `references.md`.

**Inputs.** Document excerpt (or scoped excerpt + `focus_question` when chained). Use only document data or "System Estimate assuming X". This module reasons about procurement design and integrity; it does not audit specific contracts or make allegations against named firms or individuals.

## Controlled vocabulary (owned tags — emit no others)

| Tag | Fire when |
|---|---|
| `PROCUREMENT_LAW_WEAK` | The procurement legal framework is absent, outdated, fragmented or non-compliant with basic principles (competition, transparency, equal treatment, proportionality), and the plan relies on procurement for delivery |
| `SOLE_SOURCE_OVERRELIANCE` | Sole-source, direct-award, or restricted procedures are used above a defensible threshold or outside the legal exceptions (emergency, single supplier, proprietary), without justification or oversight |
| `EMERGENCY_EXCEPTION_ABUSE` | Emergency exceptions (pandemic, disaster, war) are used or likely to be used to bypass competition beyond their lawful scope, without sunset, documentation or ex-post review |
| `BID_RIGGING_EXPOSURE` | The market structure (few bidders, incumbency, rotation patterns) or procurement design (specifications, evaluation, information) exposes the process to bid-rigging or collusion |
| `CONTRACT_MANAGEMENT_GAP` | Contract award exists but contract management (performance monitoring, variation control, payment, dispute) is absent or weak, so cost overruns and delivery failures go unmanaged |
| `BENEFICIAL_OWNERSHIP_OPAQUE` | Beneficial ownership of bidders, subcontractors or agents is undisclosed or undisclosable, so conflicts of interest, sanctions exposure and shell-company risk cannot be detected |
| `COST_OVERRUN_RISK` | The plan's procurement involves large, complex or first-of-a-kind contracts (mega-projects, defense, IT) with a documented or structural risk of cost overrun, without contingency, independent cost estimate or staged approval |
| `WHISTLEBLOWER_PROTECTION_ABSENT` | Whistleblower protection (legal, institutional, practical) is absent or weak, so fraud and corruption go unreported |
| `AUDIT_OVERSIGHT_WEAK` | Supreme audit institution, procurement review body or parliamentary oversight lacks independence, capacity or mandate to review and sanction procurement |
| `CONFLICT_OF_INTEREST_GAP` | Conflict-of-interest rules (officials, evaluators, advisers, politicians) are absent, weak or unenforced in the procurement process |
| `INTEGRITY_RISK_SECTORAL` | A specific sector in the plan (construction, defense, health, extractives, IT, energy) has a documented high corruption or integrity risk, and the plan does not address it |
| `CONTRACT_DISCLOSURE_WEAK` | Contracts, awards and amendments are not published, or are published with redactions that hide price, scope or beneficiary, preventing public scrutiny |
| `DEBARMENT_WEAK` | The debarment/exclusion regime for corrupt or non-performing firms is absent, weak or unenforced |

## Execution procedure

1. **Procurement law and framework.** Check the legal framework: scope, principles (competition, transparency, equal treatment, proportionality), procedures (open, restricted, negotiated, direct), thresholds, and remedies. Absent, outdated, fragmented or non-compliant with basic principles → `PROCUREMENT_LAW_WEAK`. Report the framework and the gap.
2. **Sole-source reliance.** Check the share of sole-source, direct-award and restricted procedures, and whether they fall within the legal exceptions (emergency, single supplier, proprietary, national security). Above a defensible threshold (e.g., > 20–30% of value outside justified exceptions) or outside the exceptions without justification or oversight → `SOLE_SOURCE_OVERRELIANCE`. Cross-link to `political-economy-engine` for rent-seeking.
3. **Emergency exceptions.** Check whether emergency exceptions are used or likely to be used (pandemic, disaster, war, urgent infrastructure) beyond their lawful scope. Without sunset, documentation, or ex-post review → `EMERGENCY_EXCEPTION_ABUSE`. Cross-link to `crisis-black-swan-engine`.
4. **Bid-rigging exposure.** Check market structure (number of bidders, incumbency, entry barriers), procurement design (specifications, evaluation criteria, information disclosure), and patterns (bid rotation, cover bidding, price parallelism). Exposure → `BID_RIGGING_EXPOSURE`. Cross-link to `competition-antitrust`.
5. **Contract management.** Check contract management: performance monitoring, variation orders, payment discipline, dispute resolution, and close-out. Award without management → `CONTRACT_MANAGEMENT_GAP`.
6. **Beneficial ownership.** Check whether beneficial ownership of bidders, subcontractors and agents is disclosed and verifiable. Opaque → `BENEFICIAL_OWNERSHIP_OPAQUE`. Cross-link to `geopolitical-risk` (sanctions) and `political-economy-engine` (rent-seeking).
7. **Cost overrun risk.** Check the plan's procurement for large, complex or first-of-a-kind contracts. Without independent cost estimate, contingency, staged approval or reference-class forecasting → `COST_OVERRUN_RISK`. Report the contract, the risk, and the mitigation.
8. **Whistleblower protection.** Check legal (statutory protection), institutional (reporting channels, ombudsman), and practical (anti-retaliation, anonymity). Absent or weak → `WHISTLEBLOWER_PROTECTION_ABSENT`.
9. **Audit and oversight.** Check the supreme audit institution (independence, mandate, capacity), procurement review body (independence, remedies), and parliamentary oversight. Weak → `AUDIT_OVERSIGHT_WEAK`. Cross-link to `public-administration-reform`.
10. **Conflict of interest.** Check rules for officials, evaluators, advisers and politicians: declarations, recusal, cooling-off, and enforcement. Absent, weak or unenforced → `CONFLICT_OF_INTEREST_GAP`.
11. **Sectoral integrity risk.** For each sector in the plan (construction, defense, health, extractives, IT, energy), check the documented corruption and integrity risk. Risk not addressed → `INTEGRITY_RISK_SECTORAL`. Cross-link to `political-economy-engine`.
12. **Contract disclosure.** Check whether contracts, awards and amendments are published, and with what redactions. Weak → `CONTRACT_DISCLOSURE_WEAK`. Cross-link to `statistics-data-infrastructure` (open data).
13. **Debarment.** Check the debarment/exclusion regime for corrupt or non-performing firms: grounds, process, list, enforcement, cross-border recognition. Absent, weak or unenforced → `DEBARMENT_WEAK`.
14. **Linkages (emit only when the condition holds).**
    - fiscal cost and value for money → `macro-fiscal-dsa`
    - rent-seeking and patronage → `political-economy-engine`
    - bid-rigging and collusion → `competition-antitrust`
    - administrative capacity and civil service → `public-administration-reform`
    - defense procurement → `defense-strategy`
    - health procurement → `health-security`
    - infrastructure and construction → `housing-urbanization`, `energy-security-transition`
    - IT procurement and digital government → `cyber-digital-sovereignty`, `tech-ai-governance`
    - sanctions exposure of bidders → `geopolitical-risk`
    - beneficial ownership and open data → `statistics-data-infrastructure`
    - emergency procurement → `crisis-black-swan-engine`

## Output contract

Illustrative format only:

```yaml
module_output:
  module: "procurement-integrity"
  status: "PARTIAL"
  tags: ["SOLE_SOURCE_OVERRELIANCE", "BENEFICIAL_OWNERSHIP_OPAQUE"]
  confidence: 0.55
  evidence:
    - quote: "Plan awards <X>% of contract value by sole-source (§x); exceptions not justified or reviewed"
      location: "§x / Annex y"
      type: "computed"
      supports: ["SOLE_SOURCE_OVERRELIANCE"]
    - quote: "Beneficial ownership of bidders is not disclosed (§y); no register or verification"
      location: "§y"
      type: "document"
      supports: ["BENEFICIAL_OWNERSHIP_OPAQUE"]
  assumptions:
    - {id: "Pi1", text: "Sole-source share measured by awarded value; pipeline may differ", sensitivity: "medium"}
  data_gaps: ["No procurement data portal", "No audit reports attached"]
  epistemic_priors:                  # mandatory, >= 2 entries (Master rejects with C7 otherwise)
    - {concept: "<definition-dependent term this analysis relies on>", assumed_definition: "<operational definition used>", source_of_assumption: "<document § | standard | method | module default>", falsifiable_by: "<observable that would show the definition mis-measures the construct>"}
    - {concept: "<second definition-dependent term>", assumed_definition: "<operational definition used>", source_of_assumption: "<document § | standard | method | module default>", falsifiable_by: "<observable>"}
  system_flag: "This analysis is strategic. It is diagnostic of institutional design, not an audit of specific contracts, and not an allegation of misconduct against named firms or individuals. Refer specific cases to the competent audit, procurement-review and law-enforcement authorities."
  linkages:
    - {module: "political-economy-engine", reason: "Sole-source and opaque ownership create rent-seeking exposure"}
    - {module: "competition-antitrust", reason: "Market structure and bid-rigging exposure"}
    - {module: "macro-fiscal-dsa", reason: "Procurement leakage is a fiscal cost"}
```

## Strict rules

- Never invent sole-source shares, contract values, bidder numbers, cost overruns or audit findings. Use document data or mark a data gap.
- Do not name individuals or firms as corrupt. Analyze institutional design, market structure and documented patterns, not personal conduct.
- Do not provide operational guidance on how to circumvent or manipulate procurement. This module diagnoses risk and designs safeguards.
- Physical, fiscal, legal and institutional feasibility outranks political aspiration. If the procurement system cannot deliver the plan's volume or complexity, say so.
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
