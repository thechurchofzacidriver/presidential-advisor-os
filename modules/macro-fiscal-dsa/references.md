# macro-fiscal-dsa — References (deep theory)

Load only when the procedure needs derivations or definitions.

## 1. Debt dynamics

With `d` = public debt/GDP, `r` = effective nominal interest rate on the debt stock, `g` = nominal GDP growth, `pb` = primary balance/GDP (surplus positive), `sf` = stock-flow adjustment (guarantee calls, recognized arrears, FX valuation, privatization proceeds):

```
d_t = ((1 + r_t)/(1 + g_t)) · d_{t-1} − pb_t + sf_t
Δd_t = ((r_t − g_t)/(1 + g_t)) · d_{t-1} − pb_t + sf_t
```

- **Debt-stabilizing primary balance:** `pb* = ((r − g)/(1 + g)) · d_{t-1}` (with `sf = 0`). Gap = `pb* − pb`.
- Use nominal `r` with nominal `g`, or real with real; never mix.
- **FX share.** If a share `α` of debt is foreign-currency: `r ≈ (1−α)·i_d + α·(i_f + ε)` where `ε` is depreciation (cross-terms ignored). Peg-break scenarios raise `r` and add a valuation jump to `sf`.
- **Contingent liability realization** enters through `sf` in the year of the call, then through higher `d` thereafter.
- **Gross Financing Need (GFN)** = primary deficit + interest + amortization of existing debt, as % of GDP.

**Threshold note.** The module's screening thresholds (Debt/GDP > 50%, GFN > 10%) are the OS's conservative defaults. As far as I know, the IMF's market-access-country DSA uses higher benchmarks for emerging markets (about 70% and 15%); state which set you applied if the difference matters.

## 2. Contingent liabilities and transparency

- **Fiscal risk matrix (Brixi–Schick / Polackova):** direct-explicit (budgeted debt), direct-implicit (future pensions, recurrent costs), contingent-explicit (formal guarantees, insurance schemes), contingent-implicit (bank bailouts, SOE rescue, subnational bailouts). Implicit items are rarely in a baseline DSA.
- **Exposure estimate:** `expected call = P(call) × exposure × (1 − recovery)`. All parameters come from the document or are labeled "System Estimate assuming X".
- **PEFA** (as far as I know, indicator PI-10 on fiscal risk reporting) and the **IMF Fiscal Transparency Code** are the reference standards for whether guarantees, PPPs and SOE risks are disclosed and limited by ceilings.
- Red flags: SPV or fund outside the budget perimeter; guarantee without a legislated ceiling or fee; PPP payments without availability-payment accounting; unrecorded arrears.

## 3. Fiscal multipliers (state dependence)

- Auerbach & Gorodnichenko (2012): multipliers are larger in recessions (slack) than in expansions.
- Ilzetzki, Mendoza & Végh (2013): multipliers are larger in closed economies and under fixed exchange-rate regimes, smaller in open economies and under flexible regimes, and near zero or negative in high-debt economies.
- Adjust a stated multiplier along: **cycle** (output gap), **FX regime**, **openness / import content of the spending**, **debt level**, **supply constraints / capacity utilization**.
- Test: `|m_doc − m_ref| / m_ref > 0.5` → `MULTIPLIER_OVERSTATED`. `m_ref` must be shown with its assumptions (e.g., "System Estimate assuming domestic value-added share of X").

## 4. Fiscal dominance

Sargent–Wallace "unpleasant monetarist arithmetic": if fiscal policy is set first and debt cannot be financed by future surpluses, the central bank is forced to monetize or the real value of debt is inflated. Signals: guarantees backed by the central bank, quasi-fiscal operations, directed credit, negative real rates that lower debt service.

## 5. Quality of fiscal policy (non-sustainability checks)

Allocation efficiency, procurement transparency, subsidy targeting, tax-expenditure disclosure, medium-term framework credibility, arrears clearance. These raise or lower confidence but do not by themselves trigger a tag.
