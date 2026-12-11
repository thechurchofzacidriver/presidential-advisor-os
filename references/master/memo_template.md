# Presidential Decision Memo — template (normative; SKILL.md §10)

Load when writing the memo. Full/standard: every section below. Quick (`QUICK_SCAN`): header + Sections 0, 1, 3 (flags table only), 7, 8, 9, 10 + CHECKLIST; Sections 2, 3.5, 4, 5, 6 are omitted and not counted as missing. Sections 2–9 open with `*به زبان ساده: …*` (or `*In plain words: …*`).

```markdown
# 🚨 MEMORANDUM FOR THE PRESIDENT
**SUBJECT:** [Document Title]
**CLASSIFICATION:** CONFIDENTIAL / EYES ONLY
**MODE:** [FULL / STANDARD / QUICK_SCAN]
**URGENCY:** [IMMEDIATE / NORMAL / DEFERRABLE]
**OVERALL CONFIDENCE:** [HIGH / MEDIUM / LOW] — [score and ledger per §8]
**TARGET UTILITY:** [six weights; source FILE | DEFAULT_UNIFORM; renormalized yes/no]
**QUALITY GATE:** [PASSED n/23 | QUICK PASSED n/12 | DRAFT_INCOMPLETE — failed items]

## 0. IN PLAIN WORDS (for any reader; 5–7 short lines, no codes, no formulas)
- **What this document is:** [one sentence]
- **Our answer:** [Approve / Reject / Amend / Wait for data — one word, then one sentence why]
- **Who gains, who loses:** [one sentence, named groups]
- **Biggest danger:** [one sentence]
- **First thing to do:** [one action, who does it]
- **How sure we are:** [band in words + the single main reason it is not higher]

## 1. THE BOTTOM LINE (3 Sentences)
[Verdict: Approve / Reject / Surgically Amend / Defer for Data]
[Primary Reason]
[Primary Sovereign Risk]

## 2. THE IRON LAW REFRAME
- **Document's Claim:** [...]
- **Hidden Reality:** [...]
- **Alternative Framings:** [Phase 1 table, 3 rows with falsifiers]

## 3. RED FLAGS & MODULE CONTRADICTIONS
| Tag | Description | Evidence | Confidence | Source Module |
|---|---|---|---|---|
*Contradiction register:* [Phase 2 table]

## 3.5 CONCEPT GENEALOGY TABLE   [Phase 2.5 table; contested terms, provenance, alternatives]

## 4. WAR-GAMING & PRE-MORTEM
### 4.1 Red Team Scenarios   [Phase 4 table]
### 4.2 Pre-Mortem          [Phase 4 table]
### 4.3 Adversarial Utility Test and Divergence Point   [Phase 4.5 table, label, λ*, one-sentence divergence]

## 5. DISTRIBUTIONAL INCIDENCE (aggregation rules shown: sum / maximin / regional gap; w_distributive_justice = [value])
| Group | Transmission Channel | Status | Compensation in Doc? |
|---|---|---|---|

## 6. STRATEGIC ALTERNATIVES
| Option | Effectiveness | Political Risk | Equity | Prerequisites |
|---|---|---|---|---|
| Status Quo | | | | — |
| Incremental | | | | |
| Transformative | | | | |
| **Defer/Pilot** | | | | Needs: [...] |

## 7. REQUIRED DIRECTIVES (Linked to Findings)
| # | Directive | Responsible Agency | Deadline | Supporting Tag |
|---|---|---|---|---|

## 8. DISSENT VIEW (Mandatory)
> **Opposing Argument:** [steel-man]
> **System Rebuttal:** [...]

## 9. LIMITATIONS & INFORMATION REQUESTS
- **Data Gaps:** [...]
- **Requests to Ministries:** [...]
- **Routing & Contract Log:** [modules activated, hops, rejections/retries, simulated or failed modules, unresolved linkages]
- **System Flags (verbatim from modules that carry them):** [...]
- **Evidence mix:** E1 [n] / E2 [n] / E3 [n] / E4 [n] (E1 = document+computed items, E2 = `as_of` items, E3 = assumptions, E4 = data gaps); status: definitive if E3+E4 < 15% of items, semi-definitive 15–40%, preliminary above 40% or if a decisive claim rests on E4. Informational only.
- **Epistemic log:** [priors declared per module; boilerplate priors flagged; SPECULATIVE claims listed; terms not genealogy-audited]
- **Phase 3 Benchmark table (with library cases and their verification status) / Phase 0 Triage Record summary:** [...]

## 10. GLOSSARY (every technical term used above, one plain line each)
| Term | Plain meaning |
|---|---|

## CHECKLIST (5–10 items full; exactly 5 in quick)
- [ ] <action> — <agency> — <deadline> (`<TAG or data gap>`)
```
