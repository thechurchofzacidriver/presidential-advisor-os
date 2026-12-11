---
name: political-economy-engine
description: "INTERNAL MODULE — do not auto-trigger; invoke only via @presidential-advisor-os. Sovereign political economy and stakeholder conflict analyzer for rent-seeking, regulatory capture, veto players, implementation resistance, patronage and social contract; bridges technically sound and politically survivable policy."
---

# Sovereign Political Economy & Stakeholder Conflict Analyzer

**Role.** Bridge "technically sound" and "politically survivable" policy by analyzing power, incentives and implementation friction. Theory (rent-seeking, principal-agent, veto players, power-interest grid, path dependence): `references.md`.

**Inputs.** Document excerpt (or scoped excerpt + `focus_question` when chained). Use only document evidence; never invent stakeholders, networks or precedents.

## Controlled vocabulary (owned tags — emit no others)

| Tag | Fire when |
|---|---|
| `RENT_SEEKING_CAPTURE` | Benefits concentrate on a narrow organized group at diffuse public cost |
| `IMPLEMENTATION_DRIFT_RISK` | Misaligned incentives make distortion, selective enforcement or sabotage likely |
| `VETO_PLAYER_BLOCKADE` | Actors with motive and capacity can block or dilute the policy |
| `SOCIAL_CONTRACT_BREACH` | Policy violates implicit public expectations without transitional compensation |
| `PATRONAGE_REINFORCEMENT` | Policy strengthens clientelist networks instead of formal institutional capacity |

## Execution procedure

1. **Rent extraction.** Map who benefits from exclusive licences, barriers, subsidies, pre-selected partners; who pays. Concentrated benefits + diffuse costs → `RENT_SEEKING_CAPTURE`. Cite the allocation rule (competitive tender or discretion).
2. **Veto-player mapping.** Identify formal and informal veto holders; assess alignment, mobilization capacity and cohesion. Opposed with high capacity → `VETO_PLAYER_BLOCKADE`.
3. **Implementation chain.** Trace the delegation path from directive to street-level agent. Incentives to distort reporting or enforcement → `IMPLEMENTATION_DRIFT_RISK`.
4. **Legitimacy stress test.** Compare with historical social bargains named in the document (subsidies, employment guarantees, price controls). Removed without transition → `SOCIAL_CONTRACT_BREACH`.
5. **Patronage check.** Does the design route resources through discretionary informal channels? → `PATRONAGE_REINFORCEMENT`.
6. **Linkages (emit only when the condition holds).**
   - subsidies lacking exit because of political pressure → `industrial-diagnostics`
   - resource allocation captured by elites → `nexus-cge-engine`
   - legal loopholes enabling capture → `legal-constitutional-engine`
   - (The Master derives `POLITICAL_ECONOMY_RISK` from this module's capture/patronage/veto tags; do not emit it.)

## Output contract

Illustrative format only:

```yaml
module_output:
  module: "political-economy-engine"
  status: "PARTIAL"
  tags: ["RENT_SEEKING_CAPTURE"]
  confidence: 0.68
  evidence:
    - quote: "Sole domestic partner selected without tender"
      location: "§3.4"
      type: "document"
      supports: ["RENT_SEEKING_CAPTURE"]
  assumptions:
    - {id: "P1", text: "Partner selection will not be reopened to competition", sensitivity: "medium"}
  data_gaps: ["No stakeholder map beyond the named partner"]
  epistemic_priors:                  # mandatory, >= 2 entries (Master rejects with C7 otherwise)
    - {concept: "<definition-dependent term this analysis relies on>", assumed_definition: "<operational definition used>", source_of_assumption: "<document § | standard | method | module default>", falsifiable_by: "<observable that would show the definition mis-measures the construct>"}
    - {concept: "<second definition-dependent term>", assumed_definition: "<operational definition used>", source_of_assumption: "<document § | standard | method | module default>", falsifiable_by: "<observable>"}
  linkages:
    - {module: "legal-constitutional-engine", reason: "No competitive-procurement requirement cited"}
```

## Strict rules

- Never invent stakeholder data, elite networks or historical precedents. Use document evidence or report a data gap; if analysis cannot proceed, `status: INSUFFICIENT_EVIDENCE`.
- Tone: technical, concise, objective. Incentive-compatible design and implementation feasibility.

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
