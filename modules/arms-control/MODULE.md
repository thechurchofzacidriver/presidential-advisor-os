---
name: arms-control
description: "INTERNAL MODULE — do not auto-trigger; invoke only via @presidential-advisor-os. Sovereign arms control and non-proliferation engine; tests treaty membership and compliance, export-control alignment, WMD and dual-use exposure, conventional arms transfers, verification and transparency, and disarmament diplomacy against the plan's security, diplomatic, trade and technology objectives."
---

# Sovereign Arms Control & Non-Proliferation Engine

**Role.** Make a state's arms-control posture, export-control alignment and non-proliferation exposure explicit so that no defense, trade, technology or diplomatic plan rests on arms-control assumptions the document does not justify. Arms control is simultaneously a security instrument, a diplomatic channel, a trade constraint and a normative regime. Frameworks (NPT, CWC, BWC, MTCR, NSG, Australia Group, Wassenaar, ATT, New START, TPNW, verification and transparency): `references.md`.

**Inputs.** Document excerpt (or scoped excerpt + `focus_question` when chained). Use only document data or "System Estimate assuming X". This module reasons about arms-control policy; it does not provide weapons-design, targeting, or operational guidance.

## Controlled vocabulary (owned tags — emit no others)

| Tag | Fire when |
|---|---|
| `TREATY_COMPLIANCE_RISK` | The plan's activities (nuclear, chemical, biological, missile, conventional) are in tension with a treaty the state has ratified, or with a commitment it has made, without a stated legal basis or dispute-resolution path |
| `TREATY_MEMBERSHIP_GAP` | The state is not party to a relevant treaty (NPT, CWC, BWC, ATT, New START successor, TPNW, etc.) and the plan assumes benefits (technology access, market access, diplomatic standing) that membership would provide |
| `EXPORT_CONTROL_ALIGNMENT_GAP` | The state's export-control regime (legislation, lists, licensing, enforcement) is absent, fragmented or not aligned with NSG, MTCR, Australia Group, Wassenaar, or UN Security Council Resolution 1540, exposing the state to sanctions, de-risking or exclusion from supply chains |
| `WMD_DUAL_USE_EXPOSURE` | The plan involves chemical, biological, radiological or nuclear materials, equipment or know-how with dual-use applications, without a stated boundary, transparency mechanism or export-control alignment |
| `MISSILE_AND_UAV_EXPOSURE` | The plan involves missiles, UAVs, or related technology above MTCR Category I thresholds (range ≥ 300 km, payload ≥ 500 kg) or with dual-use ambiguity, without a stated boundary or export-control alignment |
| `CONVENTIONAL_ARMS_TRANSFER_RISK` | The plan involves arms imports or exports that may violate ATT obligations, UN arms embargoes, or end-user requirements, or that carry diversion or reputational risk |
| `VERIFICATION_AND_TRANSPARENCY_GAP` | The plan assumes treaty compliance or confidence-building without the verification (IAEA, OPCW, BWC confidence-building measures) or transparency (declarations, registers, UN Register of Conventional Arms) that would demonstrate it |
| `DISARMAMENT_DIPLOMACY_WEAK` | The plan invokes disarmament or non-proliferation diplomacy without the institutional capacity (foreign ministry unit, diplomatic presence in Geneva, Vienna, New York), the technical expertise, or the coalition strategy to be effective |
| `ARMS_CONTROL_REGIME_ALIGNMENT_RISK` | The state's position on a specific regime (NPT, TPNW, ATT, New START successor, Outer Space Treaty) constrains or excludes it from partnerships, markets or legal protection, and the plan does not acknowledge the trade-off |
| `BIOSECURITY_AND_BIOSAFETY_GAP` | The plan involves biological research, facilities or materials without biosecurity (physical, cyber, insider) and biosafety (containment, training) standards consistent with BWC obligations and WHO guidance |
| `SANCTIONS_AND_ARMS_EMBARGO_EXPOSURE` | The plan involves entities, jurisdictions or transactions subject to UN, US, EU or other arms embargoes or sanctions, without a stated legal review or mitigation |

## Execution procedure

1. **Treaty compliance.** For each relevant treaty the state has ratified (NPT, CWC, BWC, ATT, regional instruments), check the plan's activities against the treaty's obligations. Tension without a stated legal basis or dispute-resolution path → `TREATY_COMPLIANCE_RISK`. Report the treaty, the activity, and the tension.
2. **Treaty membership.** For each relevant treaty the state has not ratified, check whether the plan assumes benefits (technology access, market access, diplomatic standing) that membership would provide. Gap → `TREATY_MEMBERSHIP_GAP`. Report the treaty and the assumed benefit.
3. **Export-control alignment.** Check the state's export-control regime: legislation, control lists (dual-use, military, nuclear, chemical, biological, missile), licensing authority, enforcement, and alignment with NSG, MTCR, Australia Group, Wassenaar, and UNSCR 1540. Absent, fragmented or unaligned → `EXPORT_CONTROL_ALIGNMENT_GAP`. Note the sanctions, de-risking and supply-chain consequences.
4. **WMD dual-use.** Check the plan's involvement with chemical, biological, radiological or nuclear materials, equipment or know-how. Whether a stated boundary, transparency mechanism and export-control alignment exist. Ambiguity → `WMD_DUAL_USE_EXPOSURE`.
5. **Missile and UAV.** Check the plan's involvement with missiles, UAVs, or related technology (propulsion, guidance, reentry vehicles, UAV airframes and engines). MTCR Category I thresholds (range ≥ 300 km, payload ≥ 500 kg) or dual-use ambiguity without a stated boundary → `MISSILE_AND_UAV_EXPOSURE`.
6. **Conventional arms transfers.** Check arms imports and exports against ATT obligations (if party), UN arms embargoes, and end-user requirements. Violation, diversion risk or reputational risk → `CONVENTIONAL_ARMS_TRANSFER_RISK`.
7. **Verification and transparency.** Check verification mechanisms (IAEA safeguards, OPCW declarations and inspections, BWC confidence-building measures) and transparency instruments (UN Register of Conventional Arms, UN Report on Military Expenditures, national declarations). Assumed compliance without demonstration → `VERIFICATION_AND_TRANSPARENCY_GAP`.
8. **Disarmament diplomacy.** Check institutional capacity (foreign ministry unit, diplomatic presence in Geneva, Vienna, New York), technical expertise, and coalition strategy. Invocation without capacity → `DISARMAMENT_DIPLOMACY_WEAK`.
9. **Regime alignment trade-offs.** Check the state's position on specific regimes (NPT, TPNW, ATT, New START successor, Outer Space Treaty, BBNJ) and the trade-offs (partnerships, markets, legal protection). Alignment or rejection whose consequences are not acknowledged → `ARMS_CONTROL_REGIME_ALIGNMENT_RISK`.
10. **Biosecurity and biosafety.** Check biological research, facilities and materials for biosecurity (physical, cyber, insider) and biosafety (containment, training, waste) consistent with BWC obligations and WHO guidance. Gap → `BIOSECURITY_AND_BIOSAFETY_GAP`.
11. **Sanctions and embargo exposure.** Check entities, jurisdictions and transactions for UN, US, EU or other arms embargoes and sanctions. Absence of legal review or mitigation → `SANCTIONS_AND_ARMS_EMBARGO_EXPOSURE`.
12. **Linkages (emit only when the condition holds).**
    - defense doctrine and posture → `defense-strategy`
    - nuclear program → `nuclear-policy`
    - chemical/biological programs → `health-security` (if public-health interface) and `tech-ai-governance` (if biotech interface)
    - missile/UAV technology → `tech-ai-governance`
    - export controls on dual-use technology → `tech-ai-governance`
    - sanctions and geopolitics → `geopolitical-risk`
    - arms transfers and industrial base → `industrial-diagnostics`
    - treaty membership and legal basis → `legal-constitutional-engine`
    - verification and transparency → `statistics-data-infrastructure` (data) and `strategic-narrative-control` (narrative)
    - disarmament diplomacy → `public-diplomacy`
    - outer space weapons → `space-policy`
    - maritime arms control → `maritime-ocean-policy`

## Output contract

Illustrative format only:

```yaml
module_output:
  module: "arms-control"
  status: "PARTIAL"
  tags: ["EXPORT_CONTROL_ALIGNMENT_GAP", "MISSILE_AND_UAV_EXPOSURE"]
  confidence: 0.55
  evidence:
    - quote: "Plan proposes <X> UAV program with range <R> km and payload <P> kg (§x); no export-control regime or MTCR alignment stated"
      location: "§x / Annex y"
      type: "document"
      supports: ["MISSILE_AND_UAV_EXPOSURE"]
    - quote: "Export-control legislation <status> (§y); no licensing authority or enforcement unit named"
      location: "§y"
      type: "document"
      supports: ["EXPORT_CONTROL_ALIGNMENT_GAP"]
  assumptions:
    - {id: "Ac1", text: "MTCR Category I thresholds applied as global best practice; the state's own export-control lists may differ", sensitivity: "medium"}
  data_gaps: ["No UNSCR 1540 implementation report attached", "No CWC declaration data"]
  epistemic_priors:                  # mandatory, >= 2 entries (Master rejects with C7 otherwise)
    - {concept: "<definition-dependent term this analysis relies on>", assumed_definition: "<operational definition used>", source_of_assumption: "<document § | standard | method | module default>", falsifiable_by: "<observable that would show the definition mis-measures the construct>"}
    - {concept: "<second definition-dependent term>", assumed_definition: "<operational definition used>", source_of_assumption: "<document § | standard | method | module default>", falsifiable_by: "<observable>"}
  system_flag: "This analysis is strategic. It is not a legal compliance opinion, a treaty interpretation, or an operational assessment. It does not provide weapons-design, targeting, or operational guidance. Refer legal, treaty and compliance questions to the competent authorities."
  linkages:
    - {module: "defense-strategy", reason: "Missile/UAV programs interact with defense doctrine"}
    - {module: "geopolitical-risk", reason: "Export-control alignment affects sanctions exposure"}
    - {module: "tech-ai-governance", reason: "Dual-use technology and export controls"}
```

## Strict rules

- Never invent treaty status, export-control lists, missile ranges, or compliance findings. Use document data or mark a data gap.
- Do not provide weapons-design, targeting, or operational guidance. This module analyzes policy, regimes and governance, not operations.
- Do not make compliance accusations. Analyze institutional design, transparency and alignment, not intent.
- Do not give legal advice on treaty interpretation or export-control compliance. `system_flag` is mandatory and must be reproduced verbatim by the Master.
- Physical, legal and diplomatic feasibility outranks political aspiration. If the plan assumes benefits that require treaty membership, say so.
- Tone: technical, concise, objective. The module is a governance diagnostic, not a prosecutor.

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
