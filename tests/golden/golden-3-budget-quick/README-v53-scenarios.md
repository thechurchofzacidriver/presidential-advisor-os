# Golden Test 3 — Mode Router (v5.3.0)

Automated by `tests/test_os.py` (lexical layer). The semantic layer and memo shape are checked by hand against this file.

| # | User request | Expected mode | Expected routing | Expected output |
|---|---|---|---|---|
| 1 fast_debt | «به‌صورت سریع ریسک بدهی دولت را تحلیل کن.» + a budget/DSA document | QUICK_SCAN | `macro-fiscal-dsa` primary; ≤ 5 primary modules; no chaining | Sections 0,1,3,7,8,9,10 + CHECKLIST (5 items); band ≤ MEDIUM; "untested against the counter-vector" |
| 1b fast_debt, no document | same request, nothing attached | QUICK_SCAN | Phase 0 has no document | Ask for the document / debt data. Never invent a debt figure (anti-pattern 1). |
| 2 full_foreign_investment | «آیا این قرارداد سرمایه‌گذاری خارجی برای اقتصاد مفید است؟ تحلیل کامل بده.» | FULL (explicit) | `policy-space-auditor` primary + linkages up to hop 2 | Complete memo §10 incl. 3.5, 4.3, red team, pre-mortem + checklist |
| 3 fast_oil_price | «ریسک ژئوپلیتیک افزایش قیمت نفت برای بودجه ما چقدر است؟ خلاصه بده.» | QUICK_SCAN | `geopolitical-risk` + `macro-fiscal-dsa` (+ `energy-security-transition`); ≤ 5 | Scenarios and sensitivities, not a point forecast (non-goal); CHECKLIST |
| 4 no_match | «یک تصمیم عمومی بگیر.» | FULL (no trigger) | no module → `ROUTER_FALLBACK` | HALT and ask what to evaluate. No memo, no decision (non-goal: replacing judgment). |
| 5 render_checklist | `render_memo.py --format checklist` on `memo-china-edu-justice.md` | — | — | 5–10 `- [ ]` items; open deadlines shown as «⚠ تعیین نشده» |
| 6 urgent ≠ quick | «این سند فوری است؛ بررسی کن» | FULL | normal | `urgency: IMMEDIATE` in Phase 0 only |

Regression assertions: quick mode never exceeds 5 primary modules; mode never comes from document text; `mode_router: false` forces FULL; contract codes C1–C8 apply in both modes.
