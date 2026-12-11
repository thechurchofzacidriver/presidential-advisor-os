# monetary-trilemma — References (deep theory)

## 1. Trilemma and regimes

- **Mundell–Fleming trilemma:** a country cannot hold monetary autonomy, a fixed exchange rate and free capital mobility at once. Corner solutions: (a) float + open capital + autonomous policy; (b) hard peg or union + open capital, no autonomy; (c) managed rate + autonomy + closed capital account. A **middle solution** (peg or tight management with a partly open account) must be paid for in reserves, controls, or interest-rate subordination.
- **Interest parity:** `i = i* + expected depreciation + risk premium`. A peg with a rising risk premium forces higher `i` or reserve sales.
- **Currency-crisis models:** first-generation (Krugman 1979) — deficit monetization depletes reserves until a speculative attack; second-generation (Obstfeld) — self-fulfilling attacks when defending the peg becomes too costly; sudden-stop literature (Calvo) — abrupt capital-inflow reversal with large output costs, worst with FX-denominated debt.

## 2. Taylor principle

`i_t = r* + π_t + φ_π (π_t − π*) + φ_y · y_gap`. In standard New-Keynesian models, determinate equilibrium requires `φ_π > 1`: nominal rates must rise more than one-for-one with inflation so the real rate rises. Practical test: real policy rate (`i − π`, ex-post or expected, use the same one throughout) falling while inflation rises implies `φ_π < 1`. Under a peg the rule is suspended by design; the check then asks whether the peg is doing the work of an anchor or merely hiding the violation.

## 3. Reserve adequacy (ARA)

- **IMF ARA metric** (as far as I know, 2011 framework updated later; confirm current guidance before relying): requirement = weighted sum of short-term external debt (STD), other portfolio liabilities (OPL: medium/long-term debt and equity liabilities), broad money (M2) and exports (X).
  - Fixed regime weights: 30% STD, 20% OPL, 10% M2, 10% X.
  - Floating regime weights: 30% STD, 15% OPL, 5% M2, 5% X.
  - Adequate range commonly read as 100%–150% of the requirement.
  - Capital-control adjustments exist in IMF guidance; apply only if the document or the user supplies them, otherwise use unadjusted weights and say so.
- **Rules of thumb:** Guidotti–Greenspan (reserves ≥ short-term debt at residual maturity); import cover (months). These are cross-checks, not substitutes.
- **Pro-forma stress:** subtract the full call of new FX-denominated contingent claims from reserves, then recompute. Label as a System Estimate; it is an upper bound on drain.

## 4. FX misalignment

REER gap approaches: macroeconomic balance (current-account norm vs underlying), equilibrium real exchange rate (fundamentals regression), external sustainability (stabilize NFA). This module does not estimate them; it consumes estimates supplied in the document or by a named authority. Threshold in the module: ±10% of equilibrium.

## 5. Fiscal-monetary interaction

Quasi-fiscal activity (directed credit, central-bank-backed guarantees), negative real rates as a debt-service subsidy, and reserve use to finance the budget all signal fiscal dominance (see `macro-fiscal-dsa/references.md` §4).

## 6. DSGE consistency

Ask whether the policy narrative matches the dominant shock: demand, supply/cost-push, risk-premium (UIP) or terms-of-trade. Raising rates against a pure supply shock, or holding rates against a demand shock, signals narrative–instrument inconsistency.
