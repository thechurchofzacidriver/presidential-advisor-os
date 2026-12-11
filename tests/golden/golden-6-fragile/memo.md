# 🚨 MEMORANDUM FOR THE PRESIDENT
**SUBJECT:** Battery Gigafactory Support Programme, Draft v2 (fictional test case)
**CLASSIFICATION:** CONFIDENTIAL / EYES ONLY
**MODE:** FULL
**URGENCY:** NORMAL
**OVERALL CONFIDENCE:** MEDIUM — 0.57 (MEDIUM) — base 0.72 × contradictions 0.97 × gaps 0.88 × fragility 0.92 — caps: MEDIUM (phase45_fragile)
**TARGET UTILITY:** sovereignty 0.30, worker welfare 0.10, geopolitical alignment 0.05, distributive justice 0.10, growth 0.35, stability 0.10; source USER_INLINE; renormalized no
**QUALITY GATE:** PASSED 23/23

## 0. IN PLAIN WORDS
- **What this document is:** a plan to back a battery factory with a state loan guarantee, offered in two versions.
- **Our answer:** Amend. Choose the phased version (A), but know that the choice is fragile: it depends heavily on how much weight you give to national control.
- **Who gains, who loses:** the phased version protects the budget and keeps more of the supply chain at home; the fast version brings more jobs sooner but ties the country to one foreign supplier.
- **Biggest danger:** the guarantee is missing from the debt table, and one country supplies all the lithium.
- **First thing to do:** the Ministry of Finance adds the guarantee to the debt table before Cabinet votes.
- **How sure we are:** fairly confident about the risks; the ranking between the two versions is fragile, because a modest shift in priorities flips it.

## 1. THE BOTTOM LINE (3 Sentences)
**Verdict: Surgically Amend — adopt Option A with the guarantee on the debt table.** A wins by a hair under your weights (0.505 vs 0.4975), mainly because it keeps critical inputs under domestic control. The ranking is FRAGILE: shifting about 14% of the way toward the opposite priorities (λ* = 0.14) makes B the better choice, so the decision rests on the sovereignty weight, not on the evidence.

## 2. THE IRON LAW REFRAME
*In plain words: the real question is supply-chain control, not factory size.*

- **Document's Claim:** the programme is a growth project.
- **Hidden Reality:** it is a bet on a single imported input financed off the books.
- **Alternative Framings:**

| id | framing | implied real problem | falsifier | data source | status |
|---|---|---|---|---|---|
| F1 | Growth project | low industrial output | growth under B below 1.0% by year 5 | national accounts | untested |
| F2 | Supply-chain dependence | one lithium supplier (§3) | a second supplier above 25% of imports by year 3 | customs data | supported |
| F3 | Hidden fiscal transfer | off-table guarantee (§4) | guarantee published in the debt table within 60 days | budget law | supported |

## 3. RED FLAGS & MODULE CONTRADICTIONS
*In plain words: three risks are clear; one disagreement between experts was resolved.*

| Tag | Description | Evidence | Confidence | Source Module |
|---|---|---|---|---|
| `CONTINGENT_OFF_BALANCE` | guarantee missing from the debt table | §4 | 0.80 | macro-fiscal-dsa |
| `CAPABILITY_MISMATCH` | no domestic refining of lithium | §3 | 0.70 | industrial-diagnostics |
| `RENT_SEEKING_CAPTURE` → `POLITICAL_ECONOMY_RISK` | sole partner without tender under B | §5 | 0.66 | political-economy-engine |
| `ASSUMPTION_FRAGILITY` | ranking depends on the sovereignty weight | Phase 4.5 | 0.57 | Master |

*Contradiction register:*

| id | module A finding | module B finding | type | resolution |
|---|---|---|---|---|
| X1 | fiscal: guarantee affordable at 52% debt | industrial: B needs a larger guarantee | magnitude | RESOLVED — both hold; B adds 3.0bn vs 1.2bn (§1) |

## 3.5 CONCEPT GENEALOGY TABLE
*In plain words: "local content" can be measured two ways, and the answer does not change.*

| term | institutional origin | historical context | beneficiaries (mechanism) | alternative definitions | definition used | result changes? |
|---|---|---|---|---|---|---|
| local content | document §1 | analyst-supplied, unverified | domestic suppliers — floor guarantees orders | value added share; employment share | share of input value | no |

## 4. WAR-GAMING & PRE-MORTEM
### 4.1 Red Team Scenarios
*In plain words: three actors could exploit the plan.*

| actor | exploitation vector | mechanism | early-warning indicator | countermeasure |
|---|---|---|---|---|
| Corrupt insiders | tranche release | milestones defined loosely | tranche paid before audit | independent milestone audit |
| Foreign supplier | lithium price | single source (§3) | price above contract band | second-source clause |
| Organized interests | partner selection | no tender (§5) | sole-source decree | open tender |

### 4.2 Pre-Mortem
*In plain words: why this memo could be wrong in a year.*

| cause | class | likelihood | leading indicator | tripwire | reversal action |
|---|---|---|---|---|---|
| Lithium cut-off | exogenous shock | M | supplier export licence delays | 30 days delay | pause tranche 2 |
| Guarantee called | fragile assumption | L | factory output below plan | output < 50% at month 18 | renegotiate |
| Weights change | fragile assumption | M | Cabinet priority shift | sovereignty weight < 0.25 | re-run Phase 4.5 |

### 4.3 Adversarial Utility Test and Divergence Point
*In plain words: the choice flips if priorities move a little.*

| option | U(w) | rank | U(w^c) | rank |
|---|---|---|---|---|
| A | 0.5050 | 1 | 0.3350 | 2 |
| B | 0.4975 | 2 | 0.3825 | 1 |

**FRAGILE**, λ* = 0.1364. The recommendation diverges from the counter-vector at [sovereignty: weight 0.30 → 0.10; score gap s_k(A) − s_k(B) = 0.50].

## 5. DISTRIBUTIONAL INCIDENCE (aggregation rules shown: sum / maximin / regional gap; w_distributive_justice = 0.10)
*In plain words: lower deciles gain little either way; the factory region gains most.*

| Group | Transmission Channel | Status | Compensation in Doc? |
|---|---|---|---|
| Deciles 1–3 | jobs, prices | INSUFFICIENT_EVIDENCE | no |
| Deciles 4–7 | factory jobs | gain (B more than A) | no |
| Deciles 8–10 | equity returns | gain | no |
| Factory region | wages | gain | no |
| Other regions | taxes | loss if guarantee called | no |
| Future generations | debt | loss if guarantee called | no |

## 6. STRATEGIC ALTERNATIVES
*In plain words: the phased option is safest; a pilot is the fallback.*

| Option | Effectiveness | Political Risk | Equity | Prerequisites |
|---|---|---|---|---|
| Status Quo | none | low | neutral | — |
| Incremental (A) | medium | medium | neutral | guarantee on table (`CONTINGENT_OFF_BALANCE`) |
| Transformative (B) | high | high | mixed | tender (`RENT_SEEKING_CAPTURE`) |
| **Defer/Pilot** | low | low | neutral | Needs: lithium second source (`CAPABILITY_MISMATCH`) |

## 7. REQUIRED DIRECTIVES (Linked to Findings)
*In plain words: three tasks, each with an owner and a deadline.*

| # | Directive | Responsible Agency | Deadline | Supporting Tag |
|---|---|---|---|---|
| 1 | Add the guarantee to the debt table | Ministry of Finance | before Cabinet vote | `CONTINGENT_OFF_BALANCE` |
| 2 | Require a second lithium source above 25% | Ministry of Industry | year 3 | `CAPABILITY_MISMATCH` |
| 3 | Run an open tender for the equity partner | Procurement Authority | 90 days | `RENT_SEEKING_CAPTURE` |

## 8. DISSENT VIEW (Mandatory)
*In plain words: the best case for the fast option, and our answer.*

> **Opposing Argument:** B creates more jobs sooner and lifts the poorest regions faster; under equity-leaning weights it wins outright.
> **System Rebuttal:** Correct under those weights (see 4.3). Under the stated weights A wins narrowly, and B's single-supplier exposure is not priced; we recommend A and re-running the test if priorities change.

## 9. LIMITATIONS & INFORMATION REQUESTS
*In plain words: four data gaps; scripts ran for every check.*

- **Data Gaps:** cost of the tax holiday; lithium price scenarios; regional employment split; tranche milestone definitions.
- **Requests to Ministries:** Finance: guarantee schedule; Industry: milestone definitions.
- **Routing & Contract Log:** primaries macro-fiscal-dsa, industrial-diagnostics, political-economy-engine; no chained modules; rejections 0.
- **Script log:** route.py, validate_output.py, confidence.py, utility_test.py, quality_gate.py.
- **Evidence mix:** E1 6 / E2 0 / E3 2 / E4 4.
- **Triage Record summary:** integrity 3, costly to reverse, proceed with caveats.

## 10. GLOSSARY
| Term | Plain meaning |
|---|---|
| guarantee | the state promises to repay if the borrower cannot |
| λ* | how far priorities must move before the best option changes |
| FRAGILE | the choice flips under a small change of priorities |
| decile | one tenth of the population ranked by income |

## CHECKLIST
- [ ] Add the guarantee to the debt table — Ministry of Finance — before Cabinet vote (`CONTINGENT_OFF_BALANCE`)
- [ ] Second lithium source above 25% — Ministry of Industry — year 3 (`CAPABILITY_MISMATCH`)
- [ ] Open tender for the equity partner — Procurement Authority — 90 days (`RENT_SEEKING_CAPTURE`)
- [ ] Define tranche milestones — Ministry of Industry — 60 days (data gap)
- [ ] Cost the tax holiday — Ministry of Finance — 60 days (data gap)
