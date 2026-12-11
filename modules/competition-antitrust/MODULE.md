---
name: competition-antitrust
description: "INTERNAL MODULE — do not auto-trigger; invoke only via @presidential-advisor-os. Sovereign competition and antitrust engine; tests market concentration, merger control, abuse of dominance, cartel and bid-rigging exposure, state-owned enterprise competition neutrality, digital-platform market power and competition-agency capacity against the plan's industrial, consumer, trade and state-aid objectives."
---

# Sovereign Competition & Antitrust Engine

**Role.** Make market structure, competitive conduct and competition-policy institutions explicit so that no industrial, trade, consumer or state-aid plan rests on markets that are captured, cartelized or uncompetitive. Competition policy is simultaneously an economic instrument, a consumer-protection tool, a trade issue and a governance test. Frameworks (market definition, concentration, merger control, abuse of dominance, cartels, SOE neutrality, digital platforms, agency capacity): `references.md`.

**Inputs.** Document excerpt (or scoped excerpt + `focus_question` when chained). Use only document data or "System Estimate assuming X". This module reasons about competition policy; it does not run an econometric merger simulation or a market investigation.

## Controlled vocabulary (owned tags — emit no others)

| Tag | Fire when |
|---|---|
| `MARKET_CONCENTRATION_HIGH` | Market concentration (HHI, CR4, top-firm share) in key sectors is above the document's own threshold or a defensible benchmark, and the plan assumes competitive outcomes without addressing it |
| `MERGER_CONTROL_GAP` | The merger-control regime (thresholds, notification, substantive test, remedies, timelines) is absent, weak, or not enforced, while the plan involves consolidation or foreign acquisition |
| `ABUSE_OF_DOMINANCE_RISK` | A dominant firm (or state-owned enterprise) is positioned to engage in exclusionary or exploitative conduct (predation, tying, refusal to deal, margin squeeze), without a stated enforcement framework |
| `CARTEL_AND_BID_RIGGING_EXPOSURE` | Procurement, licensing or market allocation in key sectors is exposed to cartels or bid-rigging, without detection, leniency or enforcement capacity |
| `SOE_COMPETITION_NEUTRALITY_GAP` | State-owned enterprises receive advantages (subsidies, guarantees, preferential access, regulatory forbearance) that distort competition with private firms, without a stated neutrality framework |
| `DIGITAL_PLATFORM_MARKET_POWER` | Digital platforms (search, e-commerce, app stores, social media, payments, cloud) hold gatekeeper power without ex-ante regulation, interoperability, or data-access rules |
| `COMPETITION_AGENCY_CAPACITY_WEAK` | The competition authority lacks independence, funding, staff, investigative powers, or judicial support to enforce the law effectively |
| `STATE_AID_DISCIPLINE_GAP` | Subsidies, tax incentives or guarantees are granted without a state-aid framework, transparency, or consistency with trade obligations (SCM Agreement, FTAs), distorting competition |
| `MARKET_DEFINITION_UNCLEAR` | The plan invokes "the market" or "competition" without defining the relevant product and geographic market, so concentration and conduct cannot be assessed |
| `REGULATORY_CAPTURE_RISK` | Sector regulators or competition authorities are described as captured by the incumbents they regulate, or their decisions are routinely reversed under industry pressure |
| `BARRIERS_TO_ENTRY_HIGH` | Licensing, standards, land, capital or regulatory barriers prevent new entrants, and the plan assumes competitive pressure without addressing them |

## Execution procedure

1. **Market definition.** For each key sector in the plan, define the relevant product and geographic market. "The market" without definition → `MARKET_DEFINITION_UNCLEAR`. Report the definition and the basis.
2. **Concentration.** Measure HHI, CR4, top-firm share, and trends. Above the document's own threshold or a defensible benchmark (HHI > 2,500 "highly concentrated" under US guidelines; HHI > 2,000 under EU guidelines, with caveats) and the plan assumes competitive outcomes → `MARKET_CONCENTRATION_HIGH`. Report the metric, the threshold, and the sector.
3. **Merger control.** Check the regime: thresholds (turnover, share, value of transaction), notification (mandatory or voluntary), substantive test (SIEC, SLC, dominance), remedies (structural, behavioral), timelines, and enforcement record. Absent, weak, or unenforced while the plan involves consolidation or foreign acquisition → `MERGER_CONTROL_GAP`.
4. **Abuse of dominance.** For each dominant firm (or SOE), check conduct: predation, tying, bundling, refusal to deal, margin squeeze, exclusive dealing, loyalty rebates. Without a stated enforcement framework → `ABUSE_OF_DOMINANCE_RISK`. Report the firm, the conduct, and the gap.
5. **Cartels and bid-rigging.** For procurement, licensing, or market allocation in key sectors, check exposure: number of bidders, bid patterns, market allocation, price parallelism. Without detection (leniency, screening, whistleblowing), or enforcement → `CARTEL_AND_BID_RIGGING_EXPOSURE`. Cross-link to `public-administration-reform` and `political-economy-engine`.
6. **SOE competition neutrality.** For SOEs, check advantages: subsidies, guarantees, preferential access to finance, land, procurement, regulatory forbearance, and exemption from competition law. Without a neutrality framework → `SOE_COMPETITION_NEUTRALITY_GAP`. Cross-link to `macro-fiscal-dsa` for the fiscal dimension.
7. **Digital platforms.** For platform markets (search, e-commerce, app stores, social media, payments, cloud), check gatekeeper power: market share, data advantage, network effects, self-preferencing, interoperability, data access. Without ex-ante regulation or equivalent → `DIGITAL_PLATFORM_MARKET_POWER`. Cross-link to `tech-ai-governance` and `cyber-digital-sovereignty`.
8. **Agency capacity.** Check the competition authority: legal independence, funding, staff (economists, lawyers), investigative powers, decision-making (administrative vs judicial), judicial review, and enforcement record. Weak → `COMPETITION_AGENCY_CAPACITY_WEAK`.
9. **State aid.** Check subsidies, tax incentives, guarantees: purpose, amount, beneficiary, transparency, and consistency with SCM Agreement (prohibited subsidies, actionable subsidies) and FTAs (state-aid chapters). Without a framework or transparency → `STATE_AID_DISCIPLINE_GAP`. Cross-link to `policy-space-auditor` (SCM) and `macro-fiscal-dsa` (fiscal cost).
10. **Regulatory capture.** Check whether sector regulators or the competition authority are described as captured, or their decisions routinely reversed under industry pressure. Evidence or credible pattern → `REGULATORY_CAPTURE_RISK`. Cross-link to `political-economy-engine`.
11. **Barriers to entry.** Check licensing, standards, land, capital, and regulatory barriers: number of licenses, time and cost to enter, incumbent advantages. High barriers while the plan assumes competitive pressure → `BARRIERS_TO_ENTRY_HIGH`. Cross-link to `public-administration-reform` (administrative burden).
12. **Linkages (emit only when the condition holds).**
    - industrial policy and national champions → `industrial-diagnostics`
    - SOE fiscal exposure → `macro-fiscal-dsa`
    - state aid and trade obligations → `policy-space-auditor`
    - digital platforms and data → `tech-ai-governance`, `cyber-digital-sovereignty`
    - procurement and integrity → `public-administration-reform`, `political-economy-engine`
    - consumer prices and inflation → `monetary-trilemma`
    - market concentration and labor monopsony → `labor-employment`
    - merger review and FDI screening → `policy-space-auditor`, `geopolitical-risk`
    - regulatory capture and rent-seeking → `political-economy-engine`
    - competition and inequality → `demographic-cohesion-engine`

## Output contract

Illustrative format only:

```yaml
module_output:
  module: "competition-antitrust"
  status: "PARTIAL"
  tags: ["MARKET_CONCENTRATION_HIGH", "SOE_COMPETITION_NEUTRALITY_GAP"]
  confidence: 0.60
  evidence:
    - quote: "Top-4 share in <sector> is <X>% (§x); HHI <Y> (computed from Table n); plan assumes competitive outcomes"
      location: "§x / Table n"
      type: "computed"
      supports: ["MARKET_CONCENTRATION_HIGH"]
    - quote: "SOE <name> receives <subsidy/guarantee> (§y); no neutrality framework or competition-law application stated"
      location: "§y"
      type: "document"
      supports: ["SOE_COMPETITION_NEUTRALITY_GAP"]
  assumptions:
    - {id: "Ca1", text: "HHI computed from firm-level revenue shares in the document; if shares are estimates, concentration is a lower bound", sensitivity: "medium"}
  data_gaps: ["No merger-control thresholds in document", "No competition-agency budget data"]
  epistemic_priors:                  # mandatory, >= 2 entries (Master rejects with C7 otherwise)
    - {concept: "<definition-dependent term this analysis relies on>", assumed_definition: "<operational definition used>", source_of_assumption: "<document § | standard | method | module default>", falsifiable_by: "<observable that would show the definition mis-measures the construct>"}
    - {concept: "<second definition-dependent term>", assumed_definition: "<operational definition used>", source_of_assumption: "<document § | standard | method | module default>", falsifiable_by: "<observable>"}
  linkages:
    - {module: "industrial-diagnostics", reason: "National-champion policy interacts with competition"}
    - {module: "policy-space-auditor", reason: "State aid and SCM obligations constrain subsidies"}
    - {module: "political-economy-engine", reason: "Regulatory capture and rent-seeking"}
```

## Strict rules

- Never invent market shares, HHI values, merger thresholds, agency budgets or state-aid amounts. Use document data or mark a data gap.
- Do not name individuals or make allegations of collusion or capture. Analyze market structure and institutional design, not personal conduct.
- Do not recommend specific enforcement actions against specific firms. Test design and feasibility, not case-specific enforcement.
- Do not give legal advice on competition law, merger review, or state aid. `system_flag` is not required for this module, but the memo's general disclaimer applies.
- Physical, fiscal and institutional feasibility outranks political aspiration. If the plan assumes competitive outcomes in a concentrated market, say so.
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
