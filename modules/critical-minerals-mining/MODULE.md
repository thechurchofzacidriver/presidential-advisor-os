---
name: critical-minerals-mining
description: "INTERNAL MODULE — do not auto-trigger; invoke only via @presidential-advisor-os. Sovereign critical minerals and mining engine; tests resource endowment, downstream processing, export-control exposure, licensing integrity, local-content and beneficiation, ESG and water/land footprint, revenue management and resource nationalism against industrial, energy-transition and defense demands."
---

# Sovereign Critical Minerals & Mining Engine

**Role.** Make a state's position in critical-mineral value chains explicit — upstream, midstream, downstream — so that no industrial, energy, defense or technology plan rests on minerals it cannot access, process or govern. Frameworks (resource endowment, processing concentration, export controls, licensing integrity, beneficiation, revenue management): `references.md`.

**Inputs.** Document excerpt (or scoped excerpt + `focus_question` when chained). Use only document data or "System Estimate assuming X". This module reasons about mineral value chains; it does not run a resource-assessment model or a price forecast.

## Controlled vocabulary (owned tags — emit no others)

| Tag | Fire when |
|---|---|
| `UPSTREAM_ENDOWMENT_UNCLEAR` | The plan assumes domestic mineral reserves or production that the document does not quantify (reserves, grade, mine life) or that is inconsistent with known geology |
| `MIDSTREAM_PROCESSING_DEPENDENCY` | Refining, smelting or separation of the target mineral is concentrated in one or a few foreign jurisdictions, with no diversification, tolling arrangement or domestic capacity plan |
| `DOWNSTREAM_LINKAGE_WEAK` | The plan produces or extracts the mineral but has no pathway to downstream value addition (cathode, magnet, alloy, cell), or the pathway is nominal without investment and technology |
| `EXPORT_CONTROL_EXPOSURE` | The mineral, its processing equipment or its downstream products are subject to foreign export controls, sanctions, or licensing regimes with no substitution or buffer |
| `LICENSING_INTEGRITY_RISK` | Mining licenses, contracts or state equity stakes are awarded through sole-source, opaque or discretionary processes, or with weak environmental/social conditions |
| `BENEFICIATION_MANDATE_UNENFORCEABLE` | A local-processing or export-ban policy exists without verification, penalty, phase-in, or an assessment of domestic processing capacity and cost |
| `WATER_LAND_FOOTPRINT_UNRESOLVED` | Mining or processing is proposed in a water-stressed or land-contested basin without an allocation, impact assessment or compensation framework |
| `RESOURCE_REVENUE_MANAGEMENT_WEAK` | Royalty, tax or state-equity revenue from mining is not captured, is volatile without a stabilization mechanism, or is not saved/invested through a transparent rule |
| `RESOURCE_NATIONALISM_ESCALATION` | The document proposes expropriation, retroactive tax changes, forced renegotiation or export bans without a legal pathway, dispute-resolution framework, or investment-climate assessment |
| `CRITICAL_MINERALS_LIST_UNGROUNDED` | The "critical minerals" list is adopted from another jurisdiction without a domestic strategic rationale, or excludes minerals the plan itself depends on |

## Execution procedure

1. **Upstream endowment.** Map reserves, grade, mine life and production for each target mineral. Quantities inconsistent with known geology, or assumed without document data → `UPSTREAM_ENDOWMENT_UNCLEAR`. Report the mineral, the stated figure, and the basis.
2. **Midstream processing.** Map refining, smelting and separation capacity for the target mineral (domestic vs foreign, by country). Concentration above the document's own target, or dependence on a single foreign jurisdiction without diversification, tolling or domestic capacity plan → `MIDSTREAM_PROCESSING_DEPENDENCY`. Report the share and the jurisdiction.
3. **Downstream linkage.** For each mineral, test whether the plan includes a credible downstream pathway: cathode/anode, magnet, alloy, cell, or finished product. Nominal pathway without investment, technology or offtake → `DOWNSTREAM_LINKAGE_WEAK`.
4. **Export-control exposure.** Check whether the mineral, processing equipment (e.g., separation technology), or downstream products are subject to foreign export controls, sanctions or licensing regimes (US, EU, China, Japan). Exposure without substitution, buffer stock or diversification → `EXPORT_CONTROL_EXPOSURE`. Report the control regime and the exposure.
5. **Licensing integrity.** Check award processes for mining licenses, contracts and state equity: competitive or sole-source, transparent or opaque, discretionary or rules-based. Environmental and social conditions (rehabilitation bond, community agreements, FPIC) present or absent. Weak process → `LICENSING_INTEGRITY_RISK`.
6. **Beneficiation mandate.** For local-processing requirements or export bans: check (a) verification mechanism, (b) penalty, (c) phase-in, (d) domestic processing capacity and cost, (e) WTO consistency (link to `policy-space-auditor`). Absence → `BENEFICIATION_MANDATE_UNENFORCEABLE`.
7. **Water and land footprint.** Map water demand (m³/t ore, m³/t refined product) and land footprint for mining and processing against basin water balance and land use. Stress or contest without allocation, impact assessment or compensation → `WATER_LAND_FOOTPRINT_UNRESOLVED`.
8. **Revenue management.** Check royalty, tax, state-equity and dividend capture; volatility (price cycles); stabilization or savings rule; transparency (EITI or equivalent). Weak capture, no stabilization, or no transparency → `RESOURCE_REVENUE_MANAGEMENT_WEAK`.
9. **Resource nationalism.** Check proposals for expropriation, retroactive tax changes, forced renegotiation, or export bans. Whether a legal pathway exists, whether dispute-resolution (ISDS, arbitration) applies, and whether the investment-climate impact is assessed. Escalation without legal and investment-climate analysis → `RESOURCE_NATIONALISM_ESCALATION`.
10. **Critical-minerals list.** Check whether the list is grounded in a domestic strategic rationale (industrial, energy, defense, technology needs) or adopted from another jurisdiction. Ungrounded or self-inconsistent → `CRITICAL_MINERALS_LIST_UNGROUNDED`.
11. **Linkages (emit only when the condition holds).**
    - downstream industrial policy → `industrial-diagnostics`
    - investment contracts and TRIMs → `policy-space-auditor`
    - export controls and sanctions → `geopolitical-risk`
    - energy transition minerals (lithium, cobalt, nickel, copper, rare earths) → `energy-security-transition`
    - semiconductor minerals (gallium, germanium, rare earths) → `tech-ai-governance`
    - defense minerals → `defense-strategy`
    - water and land footprint → `nexus-cge-engine`
    - climate impact of mining → `climate-policy`
    - revenue capture and fiscal rule → `macro-fiscal-dsa`
    - licensing and procurement integrity → `political-economy-engine`
    - community displacement and labor → `labor-employment` and `demographic-cohesion-engine`
    - environmental and social risk as narrative → `strategic-narrative-control`

## Output contract

Illustrative format only:

```yaml
module_output:
  module: "critical-minerals-mining"
  status: "PARTIAL"
  tags: ["MIDSTREAM_PROCESSING_DEPENDENCY", "BENEFICIATION_MANDATE_UNENFORCEABLE"]
  confidence: 0.60
  evidence:
    - quote: "Refining of <mineral> concentrated <X>% in <jurisdiction> (§x); no tolling or domestic capacity stated"
      location: "§x / Annex y"
      type: "computed"
      supports: ["MIDSTREAM_PROCESSING_DEPENDENCY"]
    - quote: "Export ban on <ore> from <year>; no verification, penalty or domestic capacity plan (§y)"
      location: "§y"
      type: "document"
      supports: ["BENEFICIATION_MANDATE_UNENFORCEABLE"]
  assumptions:
    - {id: "Cm1", text: "Refining concentration uses 2024–2025 trade data; it is a point-in-time benchmark, not a forecast", sensitivity: "high"}
  data_gaps: ["No reserve estimate by grade", "No water balance at the mining basin"]
  epistemic_priors:                  # mandatory, >= 2 entries (Master rejects with C7 otherwise)
    - {concept: "<definition-dependent term this analysis relies on>", assumed_definition: "<operational definition used>", source_of_assumption: "<document § | standard | method | module default>", falsifiable_by: "<observable that would show the definition mis-measures the construct>"}
    - {concept: "<second definition-dependent term>", assumed_definition: "<operational definition used>", source_of_assumption: "<document § | standard | method | module default>", falsifiable_by: "<observable>"}
  linkages:
    - {module: "policy-space-auditor", reason: "Beneficiation mandate and export ban interact with TRIMs and WTO commitments"}
    - {module: "nexus-cge-engine", reason: "Mining water demand in a stressed basin"}
    - {module: "macro-fiscal-dsa", reason: "Royalty and tax revenue volatile with price cycle"}
```

## Strict rules

- Never invent reserves, grades, production shares, refining concentration, prices or water demands. Use document data or `references.md` benchmarks, and mark data gaps.
- Do not predict mineral prices; use scenarios and sensitivities, labeled "System Estimate assuming X".
- Do not recommend expropriation, retroactive tax changes, or export bans. The module tests their legal and investment-climate implications and proposes alternatives where they exist.
- Physical, fiscal and legal feasibility outranks political aspiration. If the plan assumes downstream capacity the state does not have, say so.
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
