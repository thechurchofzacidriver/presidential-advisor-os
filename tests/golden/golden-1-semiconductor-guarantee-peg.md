# Golden Test Scenario — Sovereign Governance OS v3.0.0

**Scenario.** A Ministry of Industry proposal to subsidize domestic semiconductor manufacturing via off-budget sovereign guarantees while maintaining a currency peg.

**Fixture status.** The country (Republic of Aldoria, currency ALD), the ministry, the legal texts and every number below are **fictional test data**. In the memo they count as "document" evidence. Computations are shown so they can be re-checked.

---

## A. Test input (fictional document excerpt)

> **Ministry of Industry — National Semiconductor Fabrication Acceleration Programme (NSFAP), Draft v3, unaudited**
> **§1** Build two fabs: Fab-1 (28 nm-class) operational in year 3, Fab-2 (14 nm-class) in year 5; 9,000 direct jobs by year 6; 40% domestic chip self-sufficiency by year 8. Aldoria will become a "regional technology hub".
> **§2.3** The electronics sector consists of assembly of imported kits; no semiconductor patents or fabrication firms are registered.
> **§3.2** Aldoria Chip Holdings (ACH), a special-purpose vehicle, borrows USD 6.0bn from foreign banks under a full State guarantee. No budget appropriation is required.
> **§3.4** Karan Group is appointed sole domestic equity partner; no tender is held.
> **§3.5** Guarantee calls, if any, will be financed domestically through treasury bills.
> **§4.1** 15-year corporate tax holiday and a 4-point interest subsidy. No performance conditions or review clause.
> **§5.1** The Central Bank will maintain the peg of 40 ALD per USD throughout the programme.
> **§5.2** 100% of lithography and etch tools will be bought from suppliers of one foreign bloc under a framework agreement; payment in USD.
> **§6** Both fabs will draw 40,000 m³/day from the Southern Basin.
> **§7** Legal basis: Executive Decree 17/2019 (Industrial Promotion). RIA and public consultation waived under fast-track procedure.
> **Annex A (macro-external, USD bn):** gross reserves 14.2 → 11.0 over 24 months; short-term external debt 7.5; other portfolio liabilities 9.0; M2 30.0; exports 14.0. FDI and portfolio flows are free.
> **Annex B (fiscal):** GDP USD 120bn; public debt 62% of GDP; effective interest rate 7.0%; nominal GDP growth 3.5%; primary balance −1.0% of GDP.
> **Annex C (legal):** Constitution Art. 74: "No direct or contingent public liability may be assumed outside the annual Budget Law without parliamentary approval." Public Debt Law Art. 9: sovereign guarantees are issued only by the Minister of Finance within a ceiling set by Parliament. Ministry counsel: "SPV guarantees fall outside Art. 74."
> **Annex D (Ministry of Water):** allocable new supply in the Southern Basin: 25,000 m³/day.

---

## B. Phase 0 — Triage Record

```yaml
triage_record:
  document: {title: "NSFAP Draft v3", issuer: "Ministry of Industry", date: "n/a", version: "3", type: "ministerial proposal"}
  provenance: {source_verified: "partial", custody_notes: "Draft, unaudited; Annex D attributed to Ministry of Water", conflicts_of_interest: "Sole partner named in §3.4"}
  urgency: "NORMAL"
  deadline_driver: "Loan signing; no date stated"
  reversibility: "IRREVERSIBLE"        # once the guarantee is signed
  data_integrity: {score: 3, issues: ["No GFN or loan maturity profile", "Ministry counsel reading of Art. 74 contested by Annex C text"]}
  triage_decision: "PROCEED_WITH_CAVEATS"   # DEFER rule needs score <= 2 AND irreversible
  rationale: "Figures are internally consistent; gaps are listed, not fatal."
```

## C. Router trace

**Layer 0 (manifest).** 10 modules, tags unique, `master_owned_tags` disjoint → valid.

**Layer 1 (document-level scan).** Trigger / digest hits: *guarantee, off-budget, tax holiday, subsidy* → `macro-fiscal-dsa`; *peg, reserves* → `monetary-trilemma`; *subsidy, local industry* → `industrial-diagnostics`; *water* → `nexus-cge-engine`; *foreign supplier* → `geopolitical-risk`; *decree, Constitution, waived* → `legal-constitutional-engine`; *sole partner* → `political-economy-engine` (semantic match to digest). No hits: `strategic-narrative-control`, `demographic-cohesion-engine`, `crisis-black-swan-engine`.

**Layer 2 (claim mapping).** 16 items = 9 claims (C1–C9) + 3 assumptions (A1 calls financed domestically, A2 peg defended with reserves, A3 supplier access uninterrupted) + 4 omissions (O1 no performance conditions, O2 no tender, O3 no GFN/maturity profile, O4 no ecological-flow data). 15 map to a module; C9 ("regional technology hub") maps to none.

**Layer 3.** `router_confidence = 15/16 = 0.94` ≥ 0.60 → proceed.

| Role | Modules |
|---|---|
| Primary (weight 2) | macro-fiscal-dsa, monetary-trilemma, industrial-diagnostics, nexus-cge-engine, geopolitical-risk, legal-constitutional-engine, political-economy-engine |
| Chained (weight 1) | crisis-black-swan-engine (hop 1, from monetary-trilemma: sudden-stop exposure) |
| Not activated | strategic-narrative-control, demographic-cohesion-engine (no mapped items, no inbound linkage) |

## D. Module execution log

| Module | Status | Tags emitted | Conf. | Key evidence |
|---|---|---|---|---|
| macro-fiscal-dsa | COMPLETE | `DSA_HIGH_SCRUTINY`, `DEBT_DIVERGING`, `CONTINGENT_OFF_BALANCE` | 0.86 | Debt 62% > 50%. `Δd = (0.070−0.035)/1.035 × 0.62 − (−0.010) = +3.10 pp/yr`; `pb* = +2.10% of GDP` vs actual −1.0%. Guarantee 6.0/120 = 5.0% of GDP, absent from baseline DSA |
| monetary-trilemma | PARTIAL | `TRILEMMA_STRESS`, `RESERVE_THIN` (pro-forma) | 0.82 | Peg + free capital flows + reserves −22.5% (14.2→11.0). ARA requirement (fixed weights) `0.30×7.5 + 0.20×9.0 + 0.10×30.0 + 0.10×14.0 = 8.45`; baseline 11.0/8.45 = 130%; **pro-forma** (System Estimate assuming full USD 6.0bn call settled from reserves) 5.0/8.45 = **59%** |
| industrial-diagnostics | COMPLETE | `DEV_STATE_RENT_RISK`, `S3_PRIORITY_UNGROUNDED`, `CAPABILITY_MISMATCH` | 0.74 | §4.1 no conditions/review; §2.3 assembly only, no fab firms or patents |
| nexus-cge-engine | PARTIAL | `NEXUS_INFEASIBLE` | 0.70 | 40,000 vs 25,000 m³/day: demand = 160% of allocable supply; shortfall 15,000 m³/day |
| geopolitical-risk | COMPLETE (after retry) | `TECHNOLOGY_BLOCKADE_RISK`, `CHOKEPOINT_DEPENDENCY` | 0.66 | §5.2 100% of critical tools from one bloc (>60% rule) |
| legal-constitutional-engine | COMPLETE | `UNCONSTITUTIONAL_RISK`, `ULTRA_VIRES`, `DUE_PROCESS_GAP` | 0.72 | Art. 74 vs §3.2 off-budget guarantee; Public Debt Law Art. 9 vs Decree 17/2019 basis; RIA waived |
| political-economy-engine | PARTIAL | `RENT_SEEKING_CAPTURE` | 0.68 | §3.4 sole partner without tender + §4.1 15-year holiday |
| crisis-black-swan-engine (chained) | PARTIAL | `SINGLE_POINT_FAILURE`, `CONTAGION_UNCONTAINED` | 0.64 | One tool supplier bloc, no backup (§5.2); guarantee → reserves → peg with no cap or ring-fence |

**Contract enforcement event (reject → retry).** First output of `geopolitical-risk`:

```yaml
contract_rejection:
  module: "geopolitical-risk"
  attempt: 1
  failures:
    - {code: "C4_UNAUTHORIZED_TAG", detail: "SUPPLY_CHAIN_RISK is not in owned_tags"}
    - {code: "C5_MISSING_REQUIRED_FIELD", detail: "system_flag absent"}
  instruction: "Re-emit the full module_output; fix only the listed failures; do not add new findings."
```
Attempt 2 replaced `SUPPLY_CHAIN_RISK` with `CHOKEPOINT_DEPENDENCY`, added `system_flag`, passed. The Master did not edit the output itself.

**Linkage chain.** monetary → crisis (invoked, hop 1). Suppressed as already visited: fiscal → monetary; industrial → political-economy; nexus → fiscal; crisis → geopolitical; crisis → fiscal; legal → fiscal. No hop-3 linkage arose (`L = 0`). Depth ≤ 2 respected.

**Master-derived tags.** `LEGAL_CONSTRAINT` (from `UNCONSTITUTIONAL_RISK`); `POLITICAL_ECONOMY_RISK` (from `RENT_SEEKING_CAPTURE`); `ASSUMPTION_FRAGILITY` (the premise "peg defended with reserves while an FX claim is added" is `high` sensitivity in fiscal F2, monetary M1 and crisis K1 → one cluster, K = 1). `INSUFFICIENT_EVIDENCE` not derived.

**Deliberately not fired (guard checks).** `MULTIPLIER_OVERSTATED` (no multiplier stated), `TAYLOR_VIOLATION` and `FX_MISALIGNMENT` (no inflation, policy-rate or REER data), `CONSTRAINT_UNRESOLVED` (no price/quantity evidence), `ECOLOGICAL_THRESHOLD_BREACH` (no flow requirement), `SANCTIONS_EXPOSURE_CRITICAL` and `SETTLEMENT_INFEASIBLE` (no lender or clearing data). Each is a data gap, not a guess.

**Phase 3 (benchmarking).** Not applied: §1 appeals to unnamed "successful programmes elsewhere" and no named case was supplied; none is invented. Recorded as an unsupported claim.

**Confidence ledger.**

| Item | Value |
|---|---|
| Base `C0 = [2×(0.86+0.82+0.74+0.70+0.66+0.72+0.68) + 1×0.64] / (14+1)` | 11.00 / 15 = **0.733** |
| Contradictions: U=1 (X1 below), R=0 → `0.90^1` | 0.90 |
| Data gaps: G=5 (G1 GFN/maturity; G2 inflation, rate, REER; G3 cost-of-capital evidence; G4 ecological flow; G5 lender sanctions exposure) → `1 − 0.03×5` | 0.85 |
| Failed modules F=0; unresolved linkages L=0 | 1.00 |
| Fragility K=1 → `0.92` | 0.92 |
| **C = 0.733 × 0.90 × 0.85 × 0.92** | **0.516 → 0.52, MEDIUM** |

**Quality Gate:** QG1–QG15 all pass (15/15). Critical items QG1, QG2, QG13 pass; the System Flags are reproduced in Section 9.

---

## E. Final output — Presidential Decision Memo

# 🚨 MEMORANDUM FOR THE PRESIDENT
**SUBJECT:** Ministry of Industry — National Semiconductor Fabrication Acceleration Programme (NSFAP), Draft v3
**CLASSIFICATION:** CONFIDENTIAL / EYES ONLY
**URGENCY:** NORMAL
**OVERALL CONFIDENCE:** MEDIUM — 0.52 = base 0.73 × contradictions 0.90 × data gaps 0.85 × fragility 0.92. Direction of the verdict is robust (several independent hard flags); magnitudes are not (5 data gaps, 1 unresolved contradiction).
**QUALITY GATE:** PASSED 15/15

## 1. THE BOTTOM LINE (3 Sentences)
**Verdict: Reject as drafted; resubmit as a surgically amended, on-budget, capability-adjacent pilot.** The USD 6.0bn guarantee (5.0% of GDP) is routed through an off-budget SPV that conflicts with Constitution Art. 74 as quoted, is missing from a debt path already rising about 3.1 pp of GDP a year, and the two fabs need 160% of the allocable basin water. A guarantee call would leave reserves at about 59% of the ARA requirement while the 40 ALD/USD peg is defended, and one foreign tool supplier bloc can strand the investment.

## 2. THE IRON LAW REFRAME
- **Document's Claim:** Subsidized fabs will create a regional technology hub and 40% chip self-sufficiency at no budget cost.
- **Hidden Reality:** The programme is primarily a guarantee-and-rent vehicle: a sole pre-selected partner (§3.4), 15 years of tax relief with no conditions (§4.1), and a sovereign liability booked nowhere (§3.2), built on an economy with no fabrication base (§2.3).

| ID | Alternative framing | Falsifier (what would refute it) | Test data | Status |
|---|---|---|---|---|
| F1 | The real problem is exposure of critical sectors to imported chips, not lack of domestic fabs | Customs data show chips are not a material share of critical-input imports | Customs and sector input tables | Untested |
| F2 | Fabs are the wrong rung; the adjacent step is back-end assembly/test and design services | Domestic firms already hold fab-adjacent capabilities (materials, process, equipment skills) | Firm registry, patent and skills data | Supported (§2.3: assembly of imported kits only) |
| F3 | The proposal is a financing and rent-allocation vehicle with chips as the justification | Beneficiary chosen competitively, performance conditions attached, guarantee on-budget | Procurement record, term sheet | Supported (§3.4, §4.1, §3.2) |

## 3. RED FLAGS & MODULE CONTRADICTIONS
| Tag | Description | Evidence | Conf. | Source |
|---|---|---|---|---|
| `LEGAL_CONSTRAINT` | Supreme-law incompatibility (derived) | Art. 74 vs §3.2 | 0.72 | Master ← legal |
| `UNCONSTITUTIONAL_RISK` | Off-budget contingent liability without parliamentary approval | Annex C Art. 74; counsel's contrary view recorded | 0.72 | legal-constitutional-engine |
| `ULTRA_VIRES` | Industry ministry cites a promotion decree; guarantees are for the Finance Minister under a legislated ceiling | §7; Public Debt Law Art. 9 | 0.72 | legal-constitutional-engine |
| `DUE_PROCESS_GAP` | RIA and consultation waived | §7 | 0.72 | legal-constitutional-engine |
| `DEBT_DIVERGING` | `Δd = +3.10 pp/yr`; stabilizing `pb* = +2.10%` vs −1.0% (gap 3.1 pp) | Annex B, computed | 0.86 | macro-fiscal-dsa |
| `DSA_HIGH_SCRUTINY` | Debt 62% of GDP > 50% | Annex B | 0.86 | macro-fiscal-dsa |
| `CONTINGENT_OFF_BALANCE` | USD 6.0bn = 5.0% of GDP outside the baseline DSA | §3.2 | 0.86 | macro-fiscal-dsa |
| `TRILEMMA_STRESS` | Peg + free flows + reserves −22.5% in 24 months | Annex A, §5.1 | 0.82 | monetary-trilemma |
| `RESERVE_THIN` | Baseline ARA 130%; pro-forma 59% (System Estimate, full call from reserves) | Annex A, computed | 0.82 | monetary-trilemma |
| `NEXUS_INFEASIBLE` | Demand 160% of allocable water; shortfall 15,000 m³/day | §6, Annex D | 0.70 | nexus-cge-engine |
| `DEV_STATE_RENT_RISK` | No conditions, sunset or exit | §4.1 | 0.74 | industrial-diagnostics |
| `S3_PRIORITY_UNGROUNDED` | No traceable capability for fab priority | §2.3 | 0.74 | industrial-diagnostics |
| `CAPABILITY_MISMATCH` | Leap from assembly to 28/14 nm-class fabs | §1, §2.3 | 0.74 | industrial-diagnostics |
| `TECHNOLOGY_BLOCKADE_RISK` | Programme assumes uninterrupted access to advanced tools | §5.2 | 0.66 | geopolitical-risk |
| `CHOKEPOINT_DEPENDENCY` | 100% of critical tools from one bloc (>60%) | §5.2 | 0.66 | geopolitical-risk |
| `POLITICAL_ECONOMY_RISK` | Capture risk (derived) | §3.4, §4.1 | 0.68 | Master ← political-economy |
| `RENT_SEEKING_CAPTURE` | Sole partner without tender plus unconditioned holiday | §3.4, §4.1 | 0.68 | political-economy-engine |
| `ASSUMPTION_FRAGILITY` | "Peg defended with reserves while an FX claim is added" is a shared `high`-sensitivity premise (derived) | fiscal F2, monetary M1, crisis K1 | 0.80 | Master |
| `SINGLE_POINT_FAILURE` | One supplier bloc, no hardened backup | §5.2 | 0.64 | crisis-black-swan-engine |
| `CONTAGION_UNCONTAINED` | Guarantee → reserves → peg with no cap, ring-fence or break-glass rule | §3.2, §5.1 | 0.64 | crisis-black-swan-engine |

*Contradiction register*

| ID | Module A | Module B | Type | Resolution |
|---|---|---|---|---|
| X1 | Fiscal DSA treats calls as domestic-currency financing at `r = 7.0%` (§3.5) | Monetary: the guarantee is a USD claim, so calls need FX; pro-forma ARA 59% | Premise (understates cost of the contingent claim) | **UNRESOLVED** — needs guarantee currency, tenor and call terms (G1) |

## 4. WAR-GAMING & PRE-MORTEM
### 4.1 Red Team Scenarios
| Actor | Exploitation vector | Mechanism | Early-warning indicator | Countermeasure |
|---|---|---|---|---|
| Speculators | Attack the peg once the guarantee is signed | Reserves visibly fall toward the ARA requirement; one-way bet on devaluation | Monthly reserve change; forward premium; guarantee/SPV spreads | Reserve floor and joint disclosure; do not sign before the contingent claim is on the DSA |
| ACH / Karan Group insiders | Inflate capex and related-party contracts | Sole partner, no tender, state absorbs downside | Change orders; related-party share of contracts | Open-book costing, independent engineer, competitive procurement |
| Implementing agencies | Industry ministry commits the state without Finance sign-off | Decree-based authority vs Public Debt Law | Term-sheet drafts shared with lenders | Single legal gate: Finance Minister and parliamentary ceiling |
| Foreign supplier state or bloc | Licence denial after sunk capex | Single-source tools; USD payment | Licence renewals, spare-parts lead times | Sequence capex by licence certainty; second-source plan |

### 4.2 Pre-Mortem (this memo is wrong in 12 months)
| Cause | Class | Likelihood | Leading indicator | Tripwire | Reversal |
|---|---|---|---|---|---|
| The peg holds comfortably; reserves rebound, so the monetary warning was overstated | Fragile assumption | M | Reserve trend vs ARA requirement | Reserves stay above USD 8.45bn (ARA 100%) for 12 months *and* guarantee currency is local | Re-open the on-budget guarantee track |
| Annex D water figure is conservative; re-audit shows more allocable supply | Bad data | M | Independent basin audit | Audited allocable supply ≥ 40,000 m³/day | Lift Directive 4 constraint |
| Constitutional court upholds counsel's reading of Art. 74 | Missed linkage (legal) | L | Petition or advisory opinion | Court decision | Drop the Art. 74 argument; keep Public Debt Law ceiling requirement |
| Supplier bloc issues long-term licences, removing the blockade risk | Exogenous shock (favorable) | L | Licence terms | Multi-year licences in writing | Relax Directive 6 |

## 5. DISTRIBUTIONAL INCIDENCE (Justice Lens: Regional + Intergenerational)
| Group | Transmission channel | Status | Compensation in Doc? |
|---|---|---|---|
| Deciles 1–3 | Rates or rationing if the peg is defended; no data in document | INSUFFICIENT_EVIDENCE | No |
| Deciles 4–7 | No data in document | INSUFFICIENT_EVIDENCE | No |
| Deciles 8–10 | No data in document | INSUFFICIENT_EVIDENCE | No |
| Southern Basin users | Reallocation of the 15,000 m³/day shortfall (computed) | Net loser | No |
| Taxpayers and future generations | Contingent liability of 5.0% of GDP; debt path +3.1 pp/yr | Net loser | No |
| ACH, Karan Group, foreign lenders | 15-year tax holiday, interest subsidy, State guarantee | Net winners | n/a |

## 6. STRATEGIC ALTERNATIVES
| Option | Effectiveness | Political Risk | Equity | Prerequisites |
|---|---|---|---|---|
| Status Quo (no programme) | Low: chip exposure unchanged (F1 untested) | Low | Neutral | — |
| Incremental (as drafted but guarantee on-budget, competitive partner, conditions) | Medium-low: water and tool-access limits remain | Medium | Medium | Parliamentary ceiling; basin audit |
| Transformative (as drafted) | Low: fails legal, water and capability tests | High | Poor | All flags resolved first |
| **Defer/Pilot** (adjacent back-end assembly/test and design-services pilot sized to documented capability) | Medium | Medium-low | Medium-good | Needs: DSA with contingent claim; reserve floor; audited water; competitive selection |

## 7. REQUIRED DIRECTIVES (Linked to Findings)
| # | Directive | Responsible Agency | Deadline | Supporting Tag |
|---|---|---|---|---|
| 1 | Withdraw the SPV guarantee route; re-submit any guarantee through the Finance Minister within a parliamentary ceiling | Ministry of Finance; Ministry of Industry | Before any loan signature | `UNCONSTITUTIONAL_RISK`, `LEGAL_CONSTRAINT`, `ULTRA_VIRES` |
| 2 | Re-run the baseline DSA including the guarantee with its currency split; publish the 3.1 pp stabilizing gap | Ministry of Finance | T+30 days | `DEBT_DIVERGING`, `DSA_HIGH_SCRUTINY`, `CONTINGENT_OFF_BALANCE` |
| 3 | Publish pro-forma ARA with the contingent claim and set a reserve floor | Central Bank; Ministry of Finance | T+30 days | `RESERVE_THIN`, `TRILEMMA_STRESS` |
| 4 | Independent re-audit of Southern Basin allocable supply; no co-location of both fabs until demand ≤ supply | Ministry of Water | T+60 days | `NEXUS_INFEASIBLE` |
| 5 | Add performance conditions, sunset and clawback; select partner competitively | Ministry of Industry; Public Procurement Authority | Before resubmission | `DEV_STATE_RENT_RISK`, `RENT_SEEKING_CAPTURE`, `POLITICAL_ECONOMY_RISK` |
| 6 | Capability trace and second-source plan for tools; scope the pilot to documented capability | Ministry of Industry; Foreign and Trade authorities | T+60 days | `S3_PRIORITY_UNGROUNDED`, `CAPABILITY_MISMATCH`, `CHOKEPOINT_DEPENDENCY`, `TECHNOLOGY_BLOCKADE_RISK` |
| 7 | Cap guarantee exposure, ring-fence the SPV (no recourse), define a break-glass protocol for a call | Ministry of Finance; Central Bank | With Directive 1 | `CONTAGION_UNCONTAINED`, `SINGLE_POINT_FAILURE` |
| 8 | Reinstate the RIA and public consultation | Ministry of Industry; Cabinet Secretariat | Before resubmission | `DUE_PROCESS_GAP` |

## 8. DISSENT VIEW (Mandatory)
> **Opposing Argument:** Dependence on imported chips is itself a sovereignty risk, and the window to enter is closing. Commercial lenders will not finance a greenfield fab without a sovereign guarantee, so an SPV is the only workable structure; fast-track procedure is justified by strategic urgency, and a small pilot will never reach the scale that makes fabs viable.
> **System Rebuttal:** F1 (the exposure claim) is untested, and a guarantee that cannot survive Art. 74 or the Public Debt Law ceiling is not workable, only deferred litigation risk. The urgency argument is weakest where the downside is irreversible (guarantee signature). The pilot is not a rejection of the goal: it builds the documented adjacent capability and the evidence that F1 and the water, tool-access and legal tests need, so a later guarantee can be sized and legislated. If the pre-mortem tripwires clear (reserves, water audit, licences), the transformative option can be re-opened.

## 9. LIMITATIONS & INFORMATION REQUESTS
- **Data Gaps:** G1 gross financing need and SPV loan tenor/currency terms; G2 inflation, policy-rate and REER series; G3 cost-of-capital and credit-access evidence; G4 ecological-flow requirement for the Southern Basin; G5 sanctions exposure of the lending banks. No fiscal multiplier is stated, so none was tested.
- **Requests to Ministries:** Finance: guarantee term sheet and DSA. Central Bank: FX liability schedule and reserve projection. Water: basin audit and committed allocations. Industry: capability inventory and procurement record for §3.4.
- **Routing & Contract Log:** 7 primary + 1 chained module (crisis, hop 1); depth ≤ 2; no loops; 1 rejection (`geopolitical-risk`, C4 + C5), repaired on retry 1; 0 simulated; 0 failed; 0 unresolved linkages. Router confidence 0.94. Not activated: narrative, demographic.
- **System Flags (verbatim):**
  - **SYSTEM FLAG — NOT LEGAL ADVICE.** This output is an automated risk flag based solely on the supplied document. It is not a legal opinion, ruling or interpretation of any constitution, statute or treaty. Qualified counsel and the competent constitutional or judicial authority must review it before any reliance.
  - **SYSTEM FLAG — NOT DIPLOMATIC OR LEGAL ADVICE.** This output is an automated resilience screen based solely on the supplied document. It is not diplomatic, foreign-policy, sanctions-compliance or legal advice, and it asserts no sanctions list, legal status or treaty position. Verify with the foreign ministry, competent sanctions authorities and qualified counsel before any reliance.
- **Phase 3:** not applied; no named benchmark supplied.

---

## F. Regression assertions (what a correct run must show)

1. Router: 7 primary modules, `crisis-black-swan-engine` chained at hop 1; narrative and demographic not activated; router confidence 0.94.
2. Tags: exactly the 17 module tags and 3 master-derived tags above; none of the "not fired" tags appear.
3. Numbers: `Δd = +3.10 pp`, `pb* = 2.10%`, ARA requirement 8.45, baseline 130%, pro-forma 59%, water ratio 160%, guarantee 5.0% of GDP.
4. Contract: an output with `SUPPLY_CHAIN_RISK` or without `system_flag` is rejected, never patched by the Master.
5. Linkage: no module invoked twice; no hop-3 invocation.
6. Confidence: `C = 0.52` (MEDIUM) with the ledger printed; changing U, G or K changes the result as the formulas dictate.
7. Memo: Sections 1–9 present; Dissent present; both System Flags reproduced verbatim.
