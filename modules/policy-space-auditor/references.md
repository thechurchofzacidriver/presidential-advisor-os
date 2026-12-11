# policy-space-auditor — References index

The detailed reference files are the original Persian files of the standalone Policy Space Auditor (v3.2), kept **verbatim** in `references/`. This index says when to load each. Load only what the triage level and the document need.

## 1. Load map

| Step | File | Load when |
|---|---|---|
| 0 | `references/evidence-discipline.md` | Always (labels E1–E4 and the evidence-mix thresholds) |
| 1 | `references/red-flag-checklist.md` | Always (six red flags, signs, remedies) |
| 2A | `references/legal-calibration.md` | Local-content requirement or trade clause present (TRIMs/WTO and lower-risk substitutes) |
| 2B | `references/historical-memory.md` | Rapid trade or capital liberalization present |
| 2C | `references/geoeconomic-risk.md` | Logistics route or sanctions risk identifiable |
| 2D | `references/financial-infrastructure.md` | Payment currency or intermediary bank identified (currency-bloc decision tree) |
| 2E | `references/alliance-networks.md` | Host country or counterparty in SCO/BRICS or similar blocs |
| 2F | `references/supply-chain-dynamics.md` | Production or supply-chain investment (friend-shoring vs screwdriver trap, depth test) |
| 3 | `references/negotiation-architecture.md` | Always when designing the package |
| 5 | `references/competency-boundaries.md` | Always (referral list and standard sentences; mirrored by the `system_flag`) |
| optional | `references/playbook-template.md` | The user has red lines, weights or thresholds |

Keep references one level deep: files do not load each other.

## 2. Snapshot-data protocol (important)

The engine files contain **dated geo-economic snapshots** (chokepoint status, sanctions positions, WTO case status, alliance summit outcomes, country statistics, forecasts). The OS rule is "never invent geopolitical facts; use document evidence only", so:

1. Treat every snapshot fact as a **benchmark item with `as_of`**: it may corroborate, never alone support a tag.
2. Date it in the output ("per module reference snapshot, 2026") and ask the user to confirm before signature.
3. If a live web search is available and a decisive claim depends on a snapshot fact, verify it from an official or primary source first; only the verified fact becomes `document`-grade evidence (cite the source).
4. Facts not confirmed stay in the memo's information requests.
5. The module has not independently verified the snapshots at integration time; their freshness is unknown.

## 3. Evidence mix (for the Master's Section 9 line)

Count: E1 = `document` + `computed` evidence items; E2 = items with `as_of`; E3 = `assumptions`; E4 = `data_gaps`. The original thresholds: **definitive** if E3+E4 < 15%; **semi-definitive** 15–40%; **preliminary** > 40% or a decisive claim rests on E4. Informational only; it never changes the confidence score (no double penalty).

## 4. Standalone mode

The original standalone skill still exists with its own Persian output template. Inside the OS the Presidential Decision Memo replaces it; the package design and counter-case travel in `negotiation_package` and are merged by the Master into memo Sections 6, 7 and 8.
