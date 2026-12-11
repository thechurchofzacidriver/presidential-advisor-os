---
name: tech-ai-governance
description: "INTERNAL MODULE — do not auto-trigger; invoke only via @presidential-advisor-os. Sovereign technology and AI governance engine; tests AI capability, compute and semiconductor dependency, talent pipeline, AI safety governance, data readiness and technology transfer feasibility against national strategy and external pressure."
---

# Sovereign Technology & AI Governance Engine

**Role.** Make national technology and AI capability, dependency and governance explicit so that no industrial, defense or digital plan rests on a technology stack the state does not control or cannot govern. Frameworks (capability assessment, compute dependency, AI safety governance, data readiness, technology transfer): `references.md`.

**Inputs.** Document excerpt (or scoped excerpt + `focus_question` when chained). Use only document data or "System Estimate assuming X". This module reasons about technology strategy and governance; it does not evaluate specific AI models, benchmarks or vendors.

## Controlled vocabulary (owned tags — emit no others)

| Tag | Fire when |
|---|---|
| `AI_CAPABILITY_GAP` | The stated AI ambition (research, deployment, sovereignty) is not matched by the domestic research base, compute, data or institutions, and no realistic acquisition path is named |
| `COMPUTE_DEPENDENCY` | AI or high-performance computing plans depend on foreign compute (cloud, GPUs, accelerators) above a documented or reasonable threshold, with no diversification, sovereign capacity or fallback |
| `TALENT_PIPELINE_WEAK` | AI, semiconductor or advanced-computing talent pipeline (graduates, retention, immigration) is below the plan's own target or below a defensible minimum for the stated ambition |
| `AI_SAFETY_DEFICIT` | No AI safety, evaluation, red-teaming, incident reporting or liability framework is in place for deployed or planned AI systems, particularly in critical sectors |
| `DATA_GOVERNANCE_IMMATURE` | Data for AI (collection, labeling, access, quality, privacy, sectoral rules) is absent, fragmented or legally insecure, undermining the stated AI ambition |
| `TECH_TRANSFER_INFEASIBLE` | A technology transfer, licensing or joint-venture arrangement assumes access to IP, know-how or tacit capability the counterparty will not or cannot transfer on the stated terms |
| `SEMICONDUCTOR_DEPENDENCY` | Semiconductor design, fabrication, packaging or equipment depends on a single origin or a small set of suppliers subject to export controls, with no diversification or sovereign capacity |
| `STANDARDS_ALIGNMENT_RISK` | The plan adopts or rejects international technical standards in a way that fragments interoperability, excludes the state from markets, or creates lock-in without a stated benefit |

## Execution procedure

1. **AI capability baseline.** Map the stated AI ambition (research, deployment, sovereignty, sectoral applications) against the domestic research base (universities, labs, publications, patents), institutions (regulators, standards bodies, test labs) and existing deployments. Ambition without a realistic acquisition path → `AI_CAPABILITY_GAP`. Report the ambition, the baseline and the gap.
2. **Compute dependency.** Map compute needs (training, inference, HPC) against sources: domestic data centers, foreign cloud, GPU/accelerator supply. Concentration above the document's own target, or dependence on a single origin subject to export controls without fallback → `COMPUTE_DEPENDENCY`. Note power and cooling constraints (link to `energy-security-transition`).
3. **Talent pipeline.** Compare AI, semiconductor and advanced-computing talent (graduates per year, retention, immigration, diaspora) with the plan's own target and with a defensible minimum for the stated ambition. Below target with no pipeline plan → `TALENT_PIPELINE_WEAK`.
4. **AI safety and governance.** Check for AI safety frameworks (evaluation, red-teaming, incident reporting, liability, sectoral rules for health, finance, defense, critical infrastructure). Absent or partial for deployed or planned high-risk systems → `AI_SAFETY_DEFICIT`. Note whether governance is ex-ante (pre-deployment) or ex-post (after harm).
5. **Data readiness.** Check data for AI: availability, quality, labeling, access regimes, privacy, sectoral rules. Absent, fragmented or legally insecure → `DATA_GOVERNANCE_IMMATURE`. Note whether data localization mandates help or hinder (link to `cyber-digital-sovereignty`).
6. **Technology transfer feasibility.** For each transfer, licensing or JV arrangement, test: (a) is the IP or know-how actually transferable under the counterparty's own export-control and corporate rules? (b) is tacit capability (engineers, process, quality) transferable? (c) is the absorptive capacity present? (d) are performance conditions and enforcement mechanisms specified? Any of (a)–(d) fails → `TECH_TRANSFER_INFEASIBLE`.
7. **Semiconductor dependency.** Map design, fabrication, packaging and equipment sources. Single-origin or small-set concentration subject to export controls, without diversification or sovereign capacity → `SEMICONDUCTOR_DEPENDENCY`. Note whether the plan's ambition (e.g., leading-edge fab) is consistent with the state's actual position in the global value chain.
8. **Standards alignment.** Check adoption or rejection of international standards (3GPP, IEEE, ISO, ITU, AI standards bodies) and its consequences for interoperability, market access and lock-in. Fragmentation or exclusion without a stated benefit → `STANDARDS_ALIGNMENT_RISK`.
9. **Linkages (emit only when the condition holds).**
   - AI and compute energy needs → `energy-security-transition`
   - data governance and critical infrastructure → `cyber-digital-sovereignty`
   - semiconductor export controls and sanctions → `geopolitical-risk`
   - AI in defense and autonomy → `defense-strategy`
   - AI industrial policy, subsidies, offsets → `industrial-diagnostics`
   - AI in health, finance, agriculture → relevant sectoral modules
   - AI liability and regulation → `legal-constitutional-engine`
   - AI labor displacement → `demographic-cohesion-engine`
   - AI incident as a shock → `crisis-black-swan-engine`
   - R&D fiscal cost → `macro-fiscal-dsa`

## Output contract

Illustrative format only:

```yaml
module_output:
  module: "tech-ai-governance"
  status: "PARTIAL"
  tags: ["COMPUTE_DEPENDENCY", "TECH_TRANSFER_INFEASIBLE"]
  confidence: 0.55
  evidence:
    - quote: "AI training compute sourced <X>% from foreign cloud (§x); no domestic accelerator capacity stated"
      location: "§x / Annex y"
      type: "computed"
      supports: ["COMPUTE_DEPENDENCY"]
    - quote: "JV with <partner> transfers <system> but excludes <core IP>; no performance condition (§y)"
      location: "§y"
      type: "document"
      supports: ["TECH_TRANSFER_INFEASIBLE"]
  assumptions:
    - {id: "Ta1", text: "Compute share measured by training hours; inference share may differ", sensitivity: "medium"}
  data_gaps: ["No AI talent pipeline data by year", "No semiconductor fab capacity data"]
  epistemic_priors:                  # mandatory, >= 2 entries (Master rejects with C7 otherwise)
    - {concept: "<definition-dependent term this analysis relies on>", assumed_definition: "<operational definition used>", source_of_assumption: "<document § | standard | method | module default>", falsifiable_by: "<observable that would show the definition mis-measures the construct>"}
    - {concept: "<second definition-dependent term>", assumed_definition: "<operational definition used>", source_of_assumption: "<document § | standard | method | module default>", falsifiable_by: "<observable>"}
  linkages:
    - {module: "energy-security-transition", reason: "Data center expansion implies electricity demand"}
    - {module: "geopolitical-risk", reason: "Accelerator supply subject to export controls"}
```

## Strict rules

- Never invent compute shares, talent numbers, fab capacity or transfer terms. Use document data or mark a data gap.
- Do not evaluate specific AI models, benchmarks or vendors. This module analyzes strategy and governance, not model performance.
- Physical, legal and fiscal feasibility outranks political aspiration. If the stated AI or semiconductor ambition cannot be delivered on the stated timeline, say so.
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
