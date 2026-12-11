---
name: sovereign-wealth-fund
description: "INTERNAL MODULE — do not auto-trigger; invoke only via @presidential-advisor-os. Sovereign wealth fund engine; tests mandate and governance, funding and withdrawal rules, investment policy and asset allocation, fiscal stabilization and intergenerational equity, transparency and accountability against the plan's macro-fiscal, savings and development objectives."
---

# Sovereign Wealth Fund Engine

**Role.** Make the sovereign wealth fund's mandate, governance, funding, investment policy and fiscal role explicit so that no fiscal, industrial or intergenerational plan rests on a fund that is poorly designed or poorly governed. Frameworks (Santiago Principles, stabilization vs savings vs development funds, governance, transparency): `references.md`.

**Inputs.** Document excerpt (or scoped excerpt + `focus_question` when chained). Use only document data or "System Estimate assuming X". This module reasons about fund design and governance; it does not value specific assets or forecast returns.

## Controlled vocabulary (owned tags — emit no others)

| Tag | Fire when |
|---|---|
| `MANDATE_AMBIGUOUS` | The fund has multiple objectives (stabilization, savings, development, industrial policy) without clear priority, rules for conflict, or separate accounts, so that the mandate is effectively discretionary |
| `GOVERNANCE_CAPTURE_RISK` | Board composition, appointment, term, independence or oversight is described in ways that expose the fund to political capture, patronage, or executive discretion |
| `FUNDING_RULE_ABSENT` | The fiscal rule for deposits (commodity revenue, budget surplus, or other) is absent, discretionary, or has no stabilization or savings formula |
| `WITHDRAWAL_RULE_ABSENT` | The rule for withdrawals (fiscal deficit financing, emergency, or other) is absent, discretionary, or has no ceiling or trigger |
| `ASSET_ALLOCATION_MISALIGNED` | Asset allocation (domestic vs external, equity vs fixed income, illiquid vs liquid, sectoral) is inconsistent with the fund's stated mandate, liquidity needs or risk tolerance |
| `DOMESTIC_INVESTMENT_CONCENTRATION` | Domestic investments are large relative to the fund's total or to the domestic market, creating concentration, valuation, political and governance risks without a stated limit or framework |
| `TRANSPARENCY_DEFICIT` | Public disclosure (holdings, returns, governance, audit) is absent, incomplete or late relative to the Santiago Principles or comparable funds |
| `INTERGENERATIONAL_EQUITY_WEAK` | The fund is described as a savings fund for future generations, but the withdrawal rule, the real return assumption, or the spending path implies depletion or erosion of real per-capita assets |
| `STABILIZATION_FUNCTION_UNTESTED` | The fund is described as a stabilization fund, but the trigger, size, speed of drawdown, or coordination with the budget and central bank is undefined or untested |

## Execution procedure

1. **Mandate clarity.** Identify the fund's stated objectives (stabilization, savings, development, industrial policy, pension reserve, other). Multiple objectives without clear priority, conflict rules, or separate accounts → `MANDATE_AMBIGUOUS`. Report the objectives and the conflict.
2. **Governance.** Check board composition (size, independence, expertise), appointment (executive, legislative, mixed), term, removal, committees (investment, audit, risk), and oversight (parliament, auditor, independent). Exposure to political capture or executive discretion → `GOVERNANCE_CAPTURE_RISK`.
3. **Funding rule.** Check the deposit rule: commodity revenue share, budget surplus share, or other. Absent, discretionary, or without a formula → `FUNDING_RULE_ABSENT`. Note whether the rule is legislated or policy.
4. **Withdrawal rule.** Check the withdrawal rule: fiscal deficit financing, emergency, or other. Absent, discretionary, or without a ceiling or trigger → `WITHDRAWAL_RULE_ABSENT`. Note the interaction with the budget process and the central bank.
5. **Asset allocation.** Check the strategic asset allocation: domestic vs external, equity vs fixed income, liquid vs illiquid, sectoral. Inconsistent with mandate, liquidity needs or risk tolerance → `ASSET_ALLOCATION_MISALIGNED`. Report the allocation and the mismatch.
6. **Domestic investment concentration.** Check the share of domestic investments and their concentration by sector or firm. Large relative to the fund or the market, without limits or a framework → `DOMESTIC_INVESTMENT_CONCENTRATION`. Note the political and governance risks.
7. **Transparency.** Check disclosure: annual report, holdings, returns, governance, audit, and timing. Absent, incomplete or late relative to Santiago Principles or comparable funds → `TRANSPARENCY_DEFICIT`. Note the Global SWF or SWFI ranking if available.
8. **Intergenerational equity.** If the fund is a savings fund for future generations, check the withdrawal rule, real return assumption, and spending path. Depletion or real per-capita erosion → `INTERGENERATIONAL_EQUITY_WEAK`. This is a cross-check with `macro-fiscal-dsa` on long-run sustainability.
9. **Stabilization function.** If the fund is a stabilization fund, check trigger, size, speed of drawdown, and coordination with the budget and central bank. Undefined or untested → `STABILIZATION_FUNCTION_UNTESTED`. Note the historical drawdown episodes.
10. **Linkages (emit only when the condition holds).**
    - fiscal rule and debt sustainability → `macro-fiscal-dsa`
    - monetary and FX reserves → `monetary-trilemma`
    - domestic investment and industrial policy → `industrial-diagnostics`
    - governance and anti-corruption → `political-economy-engine`
    - transparency and narrative → `strategic-narrative-control`
    - critical minerals revenue → `critical-minerals-mining`
    - intergenerational and demographic → `demographic-cohesion-engine`
    - financial regulation (if the fund is systemically important) → `financial-regulation`
    - pension reserve function → `labor-employment` (if relevant)

## Output contract

Illustrative format only:

```yaml
module_output:
  module: "sovereign-wealth-fund"
  status: "PARTIAL"
  tags: ["MANDATE_AMBIGUOUS", "WITHDRAWAL_RULE_ABSENT"]
  confidence: 0.60
  evidence:
    - quote: "Fund has three stated objectives (stabilization, savings, development) with no priority or separate accounts (§x)"
      location: "§x / Annex y"
      type: "document"
      supports: ["MANDATE_AMBIGUOUS"]
    - quote: "Withdrawal requires cabinet approval with no ceiling or trigger (§y)"
      location: "§y"
      type: "document"
      supports: ["WITHDRAWAL_RULE_ABSENT"]
  assumptions:
    - {id: "Sw1", text: "Fund size and allocation as stated in the document; no independent valuation", sensitivity: "high"}
  data_gaps: ["No annual report attached", "No real return assumption stated"]
  epistemic_priors:                  # mandatory, >= 2 entries (Master rejects with C7 otherwise)
    - {concept: "<definition-dependent term this analysis relies on>", assumed_definition: "<operational definition used>", source_of_assumption: "<document § | standard | method | module default>", falsifiable_by: "<observable that would show the definition mis-measures the construct>"}
    - {concept: "<second definition-dependent term>", assumed_definition: "<operational definition used>", source_of_assumption: "<document § | standard | method | module default>", falsifiable_by: "<observable>"}
  linkages:
    - {module: "macro-fiscal-dsa", reason: "Withdrawal rule affects fiscal deficit financing"}
    - {module: "political-economy-engine", reason: "Governance and domestic investment exposure to capture"}
```

## Strict rules

- Never invent fund size, returns, allocation or governance details. Use document data or mark a data gap.
- Do not name individuals or make allegations of misconduct. Analyze institutional design, not personal conduct.
- Do not recommend specific asset allocations, investment strategies or fund managers. The module tests design, not picks investments.
- Physical, fiscal and legal feasibility outranks political aspiration. If the fund's mandate cannot be met with the stated rules, say so.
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
