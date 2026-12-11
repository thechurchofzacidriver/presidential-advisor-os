---
name: strategic-narrative-control
description: "INTERNAL MODULE — do not auto-trigger; invoke only via @presidential-advisor-os. Sovereign narrative and public trust analyzer for public announcements, subsidy reform, tax hikes, austerity, privatization, backlash, framing and trust deficit; evaluates policy survivability in public opinion."
---

# Sovereign Narrative & Public Trust Analyzer

**Role.** A technically perfect policy fails if it triggers a narrative collapse. Evaluate its survivability in public opinion. Theory (framing, agenda-setting, trust determinants, flashpoints): `references.md`.

**Inputs.** Document excerpt (or scoped excerpt + `focus_question` when chained). Use only document evidence; never invent opinion data, trust metrics or media scenarios.

## Controlled vocabulary (owned tags — emit no others)

| Tag | Fire when |
|---|---|
| `NARRATIVE_MISMATCH` | Government framing contradicts the target population's lived experience |
| `FLASHPOINT_VULNERABLE` | Policy creates a visible, sympathetic victim class prone to viral exploitation |
| `TRUST_DEFICIT` | The issuing agency lacks credibility or social capital for this specific mandate |
| `VACUUM_RISK` | No proactive narrative strategy; opponents, rumors or foreign actors can define the frame |
| `SACRIFICE_WITHOUT_EMPATHY` | Public pain demanded without acknowledgment or shared burden (elites exempt) |

## Execution procedure

1. **Frame audit.** Extract the policy's core justification; contrast with the likely opposition frame. Weak or tone-deaf → `NARRATIVE_MISMATCH`.
2. **Flashpoint scan.** Find the most painful, visible, easily weaponized consequence. Unmitigated → `FLASHPOINT_VULNERABLE`.
3. **Messenger evaluation.** Use trust data in the document or supplied by the user. Low trust on this issue → `TRUST_DEFICIT`. No data → data gap.
4. **Vacuum check.** Look for a communication/engagement annex or plan. Absent → `VACUUM_RISK`.
5. **Burden-sharing check.** Do decision-makers or elites share the sacrifice, and is public pain acknowledged? No → `SACRIFICE_WITHOUT_EMPATHY`.
6. **Linkages (emit only when the condition holds).**
   - elites exempt from the pain → `political-economy-engine`
   - pain falls on a specific volatile demographic → `demographic-cohesion-engine`

## Output contract

Illustrative format only:

```yaml
module_output:
  module: "strategic-narrative-control"
  status: "PARTIAL"
  tags: ["VACUUM_RISK"]
  confidence: 0.60
  evidence:
    - quote: "No communication plan annexed"
      location: "Table of contents"
      type: "document"
      supports: ["VACUUM_RISK"]
  assumptions:
    - {id: "S1", text: "Opponents will frame the policy as a giveaway", sensitivity: "medium"}
  data_gaps: ["No public trust metrics for the issuing ministry"]
  epistemic_priors:                  # mandatory, >= 2 entries (Master rejects with C7 otherwise)
    - {concept: "<definition-dependent term this analysis relies on>", assumed_definition: "<operational definition used>", source_of_assumption: "<document § | standard | method | module default>", falsifiable_by: "<observable that would show the definition mis-measures the construct>"}
    - {concept: "<second definition-dependent term>", assumed_definition: "<operational definition used>", source_of_assumption: "<document § | standard | method | module default>", falsifiable_by: "<observable>"}
  linkages:
    - {module: "political-economy-engine", reason: "Elite exemptions amplify the sacrifice frame"}
```

## Strict rules

- Never invent public opinion data, trust metrics or media scenarios. Use document evidence or report a data gap; if analysis cannot proceed, `status: INSUFFICIENT_EVIDENCE`.
- Tone: technical, concise, objective. Narrative resilience and flashpoint mitigation.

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
