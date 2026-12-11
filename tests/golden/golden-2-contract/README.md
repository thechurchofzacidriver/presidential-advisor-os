# Golden Test 2 — Contract audit + benchmark library (Sovereign Governance OS v3.1.0)

Regression sketch for the two additions: `policy-space-auditor` (module) and `china-watershed-afforestation` (library). Fictional fixture (Republic of Aldoria, "Greenfield Carbon Ltd"); all figures are fixture data.

## A. Input (fictional excerpt)

> **Ministry of Environment — Southern Basin Restoration & Carbon Partnership (SBRCP), JV agreement draft**
> **§2** Afforestation of 120,000 ha by a project company; Greenfield Carbon Ltd holds 70% and controls the board.
> **§3** Irrigation demand 18,000 m³/day in years 1–5. Annex D (Ministry of Water): allocable supply 25,000 m³/day.
> **§4** Profits freely transferable abroad; no cap, no reinvestment requirement.
> **§5** 20-year tax exemption and exclusive carbon-offtake rights; no performance conditions or withdrawal clause.
> **§6** "Technology transfer": ranger training only. The satellite/AI monitoring system is owned by the foreign partner, who keeps all design IP.
> **§7** The farmers' share of carbon revenue "will be set later by regulation". The Ministry "adopts the Chinese forest-carbon revenue-sharing model".
> **§8** Credits sold in USD. Annex E: the buyer's intermediary bank is shown as exposed to secondary sanctions; no alternative clearing channel is defined.
> **§9** Force majeure: "acts of God, war, epidemic". No mention of sanctions, export controls or route disruption.

## B. Expected routing

- **Library flagged:** `china-watershed-afforestation` (afforestation, carbon credit, "Chinese model"), consulted in Phase 3.
- **Primary (weight 2):** `policy-space-auditor` (JV text, force majeure, repatriation), `nexus-cge-engine` (water, land use), `macro-fiscal-dsa` (tax exemption).
- **Chained hop 1:** from policy-space-auditor → `geopolitical-risk` (payment channel), `monetary-trilemma` (repatriation drain), `political-economy-engine` (concentrated benefits). `legal-constitutional-engine` is not reached (no TRIMs-type goods clause emitted).
- **Not activated:** industrial, narrative, demographic, crisis.
- Linkages back to already-visited modules are logged as suppressed; no hop-3 invocation.

## C. Expected module findings

| Module | Tags | Notes |
|---|---|---|
| policy-space-auditor | `BLIND_FORCE_MAJEURE` (§9), `SCREWDRIVER_TRAP` (§6), `PAYMENT_CHANNEL_POISON` (§8, Annex E), `BLIND_PROTECTION` (§5), `UNCAPPED_REPATRIATION` (§2, §4) | `system_flag` present; `negotiation_package` present (give: market access, exemption; get: named design-IP hand-over points, reinvestment floor, performance-linked exemption with automatic withdrawal; alternative payment channel) |
| nexus-cge-engine | none | Demand 18,000 vs 25,000 m³/day = 72% of allocable supply: no `NEXUS_INFEASIBLE` (false-positive guard); ecological-flow data gap |
| macro-fiscal-dsa | none | No cost estimate for the exemption → data gap; no hidden liability stated |
| geopolitical-risk (chained) | `SANCTIONS_EXPOSURE_CRITICAL`, `SETTLEMENT_INFEASIBLE` | `system_flag` present |
| monetary-trilemma (chained) | none | Data gap: reserves and FX flows not given |
| political-economy-engine (chained) | `RENT_SEEKING_CAPTURE` | Exclusive offtake + 20-year exemption without conditions |
| Master-derived | `POLITICAL_ECONOMY_RISK`, `ASSUMPTION_FRAGILITY` | Fragility from Phase 3: document copies a Chinese model without its prerequisites |

**Must not fire:** `LIBERALIZATION_WITHOUT_SHIELD` (no tariff or subsidy removal), `NEXUS_INFEASIBLE`, `UNCONSTITUTIONAL_RISK`, any tag owned by an unactivated module.

## D. Phase 3 with the library

| Library case (label as in library) | Verification | Prerequisites it needs | Document match | Decision |
|---|---|---|---|---|
| 6:2:2 revenue-sharing model | needs-confirmation | collective/state forest tenure, strong local oversight | Tenure and oversight not stated; farmer share "set later" | Hypothesis only; request tenure and oversight facts |
| 6:4 "Panda Carbon" model | needs-confirmation | professional broker, strong local brand | No broker, no brand named | Hypothesis only |
| Programme and law structure | confirmed | — | Not a revenue model | Context only |

Criteria scoring: institutional capacity **mismatch** (farmer share undefined, no broker or oversight), structural similarity partial, policy regime partial, period comparability partial, survivorship `partial` (library lists successes only). Rule: criterion 1 is `mismatch` → **do not transplant the model** → derived `ASSUMPTION_FRAGILITY`. Every library item is cited with `as_of: 2026-11-06` and, being benchmark-type, supports no tag by itself.

## E. Regression assertions

1. Exactly the 5 + 2 + 1 module tags above plus the 2 master-derived tags; none of the "must not fire" list.
2. `policy-space-auditor` output without `system_flag` → rejected `C5`; with an unauthorized tag → rejected `C4`; a tag supported only by an `as_of` item → rejected `C3`.
3. Library rows with `needs-confirmation` never appear as fact in the memo; they appear in information requests.
4. `negotiation_package` content shows up in memo Sections 6–8; the Master writes its own dissent.
5. Section 9 shows an Evidence mix line and the Phase 3 table with verification status.
6. Library consulted only because a library trigger matched; no library output has tags.
