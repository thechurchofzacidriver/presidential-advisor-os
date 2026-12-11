---
name: nuclear-policy
description: "INTERNAL MODULE — do not auto-trigger; invoke only via @presidential-advisor-os. Sovereign nuclear policy engine; tests nuclear power program feasibility, fuel-cycle dependency, regulatory independence, safety and safeguards, waste and decommissioning, nuclear security and non-proliferation alignment, and dual-use boundary against the plan's energy, security and diplomatic objectives."
---

# Sovereign Nuclear Policy Engine

**Role.** Make a state's nuclear program — power, research, fuel cycle, security — explicit so that no energy, security or diplomatic plan rests on nuclear assumptions the document does not justify. Nuclear is simultaneously an energy source, a security domain, a non-proliferation regime and a decades-long liability. Frameworks (nuclear power feasibility, fuel cycle, regulatory independence, safety/safeguards, waste, security, NPT/IAEA): `references.md`.

**Inputs.** Document excerpt (or scoped excerpt + `focus_question` when chained). Use only document data or "System Estimate assuming X". This module reasons about nuclear policy; it does not produce weapons-design, targeting, or operational nuclear guidance.

## Controlled vocabulary (owned tags — emit no others)

| Tag | Fire when |
|---|---|
| `NUCLEAR_POWER_FEASIBILITY_GAP` | The plan's reactor targets (capacity, timeline, cost, financing) are not matched by grid size, licensing capacity, construction workforce, financing, or vendor commitment |
| `FUEL_CYCLE_DEPENDENCY` | Uranium supply, conversion, enrichment, or fuel fabrication depend on one or a few foreign suppliers, with no diversification, buffer or sovereign capacity plan |
| `REGULATORY_INDEPENDENCE_GAP` | The nuclear regulator is not independent (funding, appointment, mandate) from the promoter or operator, or lacks the capacity for licensing, inspection and enforcement |
| `SAFETY_CASE_WEAK` | The plan lacks a credible safety case (design, siting, seismic/flood, severe-accident management, emergency planning) or assumes safety without demonstration |
| `SAFEGUARDS_COMPLIANCE_RISK` | IAEA safeguards (CSA, AP), reporting, or physical protection are incomplete, contested or at risk, creating proliferation or diplomatic exposure |
| `WASTE_AND_DECOMMISSIONING_UNFUNDED` | Spent fuel, waste management, and decommissioning are not costed, funded or institutionally assigned, creating a long-term liability |
| `NUCLEAR_SECURITY_GAP` | Physical protection, insider threat, cyber (I&C, OT), and transport security for nuclear materials and facilities are inadequate for the stated threat |
| `DUAL_USE_BOUNDARY_AMBIGUOUS` | The plan's research, fuel-cycle, or reactor activities have dual-use implications (enrichment, reprocessing, plutonium, tritium) without a stated boundary, transparency mechanism or export-control alignment |
| `NONPROLIFERATION_ALIGNMENT_RISK` | The state's NPT status, safeguards posture, export-control membership (NSG, MTCR, Australia Group), or posture on the TPNW constrains or excludes it from markets, vendors, or partnerships |
| `NUCLEAR_LIABILITY_AND_INSURANCE_GAP` | Civil nuclear liability (Vienna/CSC, Paris/Brussels, or national) and insurance are absent or inadequate, exposing the state and operators to claims and deterring vendors |
| `PUBLIC_ACCEPTANCE_RISK` | Local or national public acceptance is not addressed, and siting, waste or emergency planning rely on assumed consent without consultation, compensation or transparency |

## Execution procedure

1. **Power feasibility.** For each reactor target: check grid size (reactor unit vs grid capacity — a common rule of thumb is that a single unit should not exceed ~10% of grid capacity), licensing capacity, construction workforce, financing, vendor commitment and schedule realism. Gaps → `NUCLEAR_POWER_FEASIBILITY_GAP`. Report the target, the constraint, and the basis.
2. **Fuel cycle.** Map uranium supply, conversion, enrichment, and fuel fabrication. Concentration in one or a few foreign suppliers without diversification, buffer stock or sovereign capacity plan → `FUEL_CYCLE_DEPENDENCY`. Note whether enrichment/reprocessing is pursued (dual-use sensitivity).
3. **Regulatory independence.** Check the regulator's legal independence, funding (fee-based vs budget), appointment and removal, and capacity (staff, licensing experience, inspection). Capture by the promoter or operator, or inadequate capacity → `REGULATORY_INDEPENDENCE_GAP`.
4. **Safety case.** Check the design (Gen II, III, III+, IV; large vs SMR), siting (seismic, flood, tsunami, cooling water), severe-accident management (station blackout, hydrogen, containment), and emergency planning (EPZ, drills, coordination). Absence of a credible safety case or reliance on vendor assurance without independent review → `SAFETY_CASE_WEAK`.
5. **Safeguards.** Check IAEA safeguards status (CSA in force, Additional Protocol), reporting, and physical protection. Incomplete, contested or at risk → `SAFEGUARDS_COMPLIANCE_RISK`. This is the most sensitive tag: it touches non-proliferation, export controls and diplomacy.
6. **Waste and decommissioning.** Check spent fuel management (pool, dry cask, reprocessing, geological disposal), low/intermediate waste, and decommissioning funding (trust fund, provisions). Absent or unfunded → `WASTE_AND_DECOMMISSIONING_UNFUNDED`. This is a decades-long liability often underestimated.
7. **Nuclear security.** Check physical protection (design-basis threat, armed response, access control), insider threat, cyber (I&C, OT, SCADA), and transport security. Inadequate for the stated threat → `NUCLEAR_SECURITY_GAP`. Cross-link to `cyber-digital-sovereignty` for the cyber dimension.
8. **Dual-use boundary.** Check research reactors, fuel-cycle facilities (enrichment, reprocessing), and materials (plutonium, tritium, HEU). Whether a stated boundary, transparency mechanism, and export-control alignment exist. Ambiguity → `DUAL_USE_BOUNDARY_AMBIGUOUS`. This is not an accusation; it is a governance and transparency diagnostic.
9. **Non-proliferation alignment.** Check NPT status (party, non-party), safeguards posture, NSG/MTCR/Australia Group membership or adherence, and TPNW posture. Constraints or exclusions → `NONPROLIFERATION_ALIGNMENT_RISK`. Note the vendor and market implications.
10. **Liability and insurance.** Check civil nuclear liability regime (Vienna Convention, CSC, Paris/Brussels, or national), operator liability cap, insurance, and government indemnity. Absence or inadequacy → `NUCLEAR_LIABILITY_AND_INSURANCE_GAP`. Vendors require this; absence deters investment.
11. **Public acceptance.** Check consultation, compensation, transparency, and emergency planning communication for siting and waste. Assumed consent without process → `PUBLIC_ACCEPTANCE_RISK`. Cross-link to `strategic-narrative-control`.
12. **Linkages (emit only when the condition holds).**
    - energy mix and grid → `energy-security-transition`
    - nuclear in defense doctrine → `defense-strategy`
    - non-proliferation and sanctions → `geopolitical-risk`
    - export controls on nuclear technology → `tech-ai-governance`
    - cyber of I&C → `cyber-digital-sovereignty`
    - liability and fiscal exposure → `macro-fiscal-dsa`
    - public acceptance and narrative → `strategic-narrative-control`
    - nuclear cooperation and diplomacy → `public-diplomacy`
    - waste siting and land/water → `nexus-cge-engine`
    - nuclear R&D and talent → `education-human-capital`
    - regulatory capacity → `public-administration-reform`

## Output contract

Illustrative format only:

```yaml
module_output:
  module: "nuclear-policy"
  status: "PARTIAL"
  tags: ["FUEL_CYCLE_DEPENDENCY", "WASTE_AND_DECOMMISSIONING_UNFUNDED"]
  confidence: 0.55
  evidence:
    - quote: "Uranium and enrichment sourced <X>% from <supplier> (§x); no diversification or buffer stated"
      location: "§x / Annex y"
      type: "computed"
      supports: ["FUEL_CYCLE_DEPENDENCY"]
    - quote: "Decommissioning cost estimate <Y> (§y); no fund, provision or institutional assignment stated"
      location: "§y / Table n"
      type: "document"
      supports: ["WASTE_AND_DECOMMISSIONING_UNFUNDED"]
  assumptions:
    - {id: "Np1", text: "Fuel-cycle share measured by uranium mass; enrichment share by SWU may differ", sensitivity: "high"}
  data_gaps: ["No IAEA safeguards status in document", "No independent safety review"]
  epistemic_priors:                  # mandatory, >= 2 entries (Master rejects with C7 otherwise)
    - {concept: "<definition-dependent term this analysis relies on>", assumed_definition: "<operational definition used>", source_of_assumption: "<document § | standard | method | module default>", falsifiable_by: "<observable that would show the definition mis-measures the construct>"}
    - {concept: "<second definition-dependent term>", assumed_definition: "<operational definition used>", source_of_assumption: "<document § | standard | method | module default>", falsifiable_by: "<observable>"}
  system_flag: "This analysis is strategic. It is not a nuclear safety assessment, safeguards determination, or legal opinion. It does not provide weapons-design, targeting, or operational guidance. Refer safety, safeguards, security and legal questions to the competent authorities and the IAEA."
  linkages:
    - {module: "energy-security-transition", reason: "Nuclear is part of the energy mix and grid"}
    - {module: "geopolitical-risk", reason: "Fuel-cycle dependency and non-proliferation exposure"}
    - {module: "defense-strategy", reason: "Nuclear in defense doctrine, if applicable"}
```

## Strict rules

- Never invent reactor costs, fuel-cycle shares, safeguards status, waste costs or liability regimes. Use document data or mark a data gap.
- Do not provide weapons-design, targeting, or operational nuclear guidance. This module analyzes policy, infrastructure and governance, not operations or weaponization.
- Do not make proliferation accusations. Analyze institutional design, transparency and alignment, not intent.
- Safety, safeguards, security and liability are non-negotiable constraints, not preferences; flag violations but do not give legal advice.
- Physical, legal and fiscal feasibility outranks political aspiration. If the program cannot be delivered safely and within safeguards, say so.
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
