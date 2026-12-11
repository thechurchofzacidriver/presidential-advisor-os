<p align="center"><img src="docs/assets/banner.png" alt="Sovereign Governance OS — presidential-advisor-os" width="100%"></p>

<p align="center">
<a href="https://github.com/thechurchofzacidriver/presidential-advisor-os/actions/workflows/ci.yml"><img src="https://github.com/thechurchofzacidriver/presidential-advisor-os/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
<img src="https://img.shields.io/badge/version-6.0.0-1f3a5f" alt="version 6.0.0">
<img src="https://img.shields.io/badge/modules-56-b08d57" alt="56 modules">
<img src="https://img.shields.io/badge/python-3.11%2B-3776ab" alt="Python 3.11+">
<a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-green" alt="MIT"></a>
</p>

# 🏛️ Sovereign Governance OS

**English.** An agent skill that reviews national-level documents (budget bills, development plans, central-bank directives, investment contracts) and returns an **Executive Decision Memo** under explicit uncertainty. A master orchestrator routes the document to 56 specialist modules, enforces a strict YAML output contract, captures dissent, runs a red team and pre-mortem, and stress-tests the verdict against the decision-maker's own weights. Every check that can be computed is computed by a script, not asserted by the model.

**فارسی.** اسکیلی برای عامل‌های هوش مصنوعی که سندهای سطح ملی (لایحهٔ بودجه، برنامهٔ توسعه، بخشنامهٔ بانک مرکزی، قرارداد سرمایه‌گذاری) را بررسی می‌کند و یک **ممو تصمیم برای رئیس‌جمهور** با عدم‌قطعیت صریح تحویل می‌دهد. Master سند را به ۵۶ ماژول تخصصی می‌فرستد، قرارداد خروجی را سخت‌گیرانه اجرا می‌کند، صدای مخالف را ثبت می‌کند، تیم قرمز و پیش‌مرگ‌نگاری اجرا می‌کند و حکم را در برابر وزن‌های خود تصمیم‌گیر می‌آزماید. هر بررسی محاسبه‌پذیر را یک اسکریپت انجام می‌دهد، نه ادعای مدل.

> All example memos in this repo describe the **fictional Republic of Aldoria**. This is an analysis tool, not policy advice.
> همهٔ مموهای نمونه دربارهٔ کشور خیالی «آلدوریا» هستند. این ابزار تحلیل است، نه توصیهٔ سیاستی.

<p align="center"><img src="docs/assets/demo-memo.png" alt="Rendered example memo (golden-6, fictional)" width="85%"></p>

---

## Three modes · سه حالت

| Mode | Trigger (fa / en) | Output | Budget |
|---|---|---|---|
| `QUICK_SCAN` | «سریع»، «خلاصه» / quick, summary | 1-page memo + 5-item action checklist, Dissent kept | ≤ 5 primary modules, 12 calls |
| `STANDARD` | «استاندارد» / standard | Full memo without Phase 4.5 and genealogy | ≤ 6 primary, 24 calls |
| `FULL` (default) | «تحلیل کامل»، «مموی رسمی» / full | All phases, red team, adversarial utility test, concept genealogy | per manifest |

Mode is read from **your request only**, never from the document text.

## Quickstart

**Claude (claude.ai / Claude Code):** download `presidential-advisor-os.skill` from the [latest release](https://github.com/thechurchofzacidriver/presidential-advisor-os/releases/latest) and add it as a skill. Then attach a document and write: «به‌صورت سریع ریسک بدهی این لایحه را بررسی کن.»

**Other agents (Kimi, Grok, any LLM with files + Python):** give the model `SKILL.md` and `manifest.index.yaml`; see [`docs/RUNTIMES.md`](docs/RUNTIMES.md).

**Scripts only:**
```bash
pip install -r requirements.txt
python scripts/route.py --doc bill.md "سریع بررسی کن"          # mode + candidate modules
python scripts/validate_output.py --module macro-fiscal-dsa --output out.yaml   # contract C1–C8
python scripts/confidence.py run.yaml                            # §8 confidence with ledger
python scripts/utility_test.py options.yaml --weights presets/objective_vectors/growth-first.yaml
python scripts/quality_gate.py --memo memo.md --mode full        # 23-item gate
python scripts/render_memo.py --input memo.md --format html -o memo.html   # also md|checklist|pdf|docx|pptx
```
Exit codes: `0` ok · `1` check failed · `2` input/manifest error · `3` optional dependency missing.

## What the scripts guarantee

| Check | Script | Normative text |
|---|---|---|
| Manifest integrity (M1–M13, hashes) | `validate_manifest.py`, `build_manifest.py` | `references/master/` |
| Routing + mode selection | `route.py` | SKILL.md §0, §4 |
| Module output contract, genealogy, invariance | `validate_output.py` | `references/master/contract.md`, `genealogy.md` |
| Overall confidence (caps, penalties, ledger) | `confidence.py` | `references/master/confidence.md` |
| Phase 4.5 adversarial utility test (λ\*, k\*) | `utility_test.py` | `references/master/utility.md` |
| Quality Gate (23 items; quick 12) | `quality_gate.py` | `references/master/quality_gate.md` |

If scripts cannot run, the memo says `UNVERIFIED_BY_SCRIPT` for each affected item instead of pretending.

## Objective presets · وزن‌های آماده

`presets/objective_vectors/`: `stability-first`, `growth-first`, `justice-first`. These are value choices, shown in the memo header as `PRESET:<name>`. The default `objective_vector.yaml` is a neutral near-uniform placeholder.

## Data packs

`data_packs/wdi-mini/` is an **empty placeholder** for World Bank WDI indicators. No numbers ship with the repo; fill it yourself with `scripts/fetch_wdi.py` (network needed). Until then every lookup returns `DATA_GAP`.

## Modules · ماژول‌ها

<!-- MODULES:BEGIN -->
| # | ماژول | کاربرد | تگ‌ها |
|---|---|---|---|
| 1 | `macro-fiscal-dsa` | پایداری بدهی دولت، کسری بودجه، ضمانت‌ها و بدهی‌های پنهان را می‌سنجد. | 4 |
| 2 | `monetary-trilemma` | نرخ ارز، تورم، ذخایر ارزی و سیاست بانک مرکزی را بررسی می‌کند. | 4 |
| 3 | `industrial-diagnostics` | سیاست صنعتی، پیچیدگی اقتصادی و ظرفیت تولید را ارزیابی می‌کند. | 4 |
| 4 | `nexus-cge-engine` | اثر زنجیره‌ای سیاست بر آب، انرژی، غذا و کل اقتصاد را شبیه‌سازی می‌کند. | 4 |
| 5 | `geopolitical-risk` | تحریم، رقابت قدرت‌ها و ریسک ژئوپلیتیک یک تصمیم را می‌سنجد. | 5 |
| 6 | `legal-constitutional-engine` | سازگاری سند با قانون اساسی، قوانین و معاهدات را بررسی می‌کند. | 6 |
| 7 | `political-economy-engine` | برندگان و بازندگان، رانت و گروه‌های ذی‌نفوذ را شناسایی می‌کند. | 5 |
| 8 | `strategic-narrative-control` | روایت رسانه‌ای، پذیرش عمومی و ریسک اعتماد را بررسی می‌کند. | 5 |
| 9 | `demographic-cohesion-engine` | اثر سیاست بر جمعیت، نسل‌ها، مناطق و انسجام اجتماعی را می‌سنجد. | 5 |
| 10 | `crisis-black-swan-engine` | شوک‌ها، بحران‌های نادر و تاب‌آوری را آزمون می‌کند. | 5 |
| 11 | `policy-space-auditor` | فضای سیاستی، اهرم‌ها و بستهٔ مذاکره در قراردادهای خارجی را ممیزی می‌کند. | 7 |
| 12 | `water-resources-management` | مدیریت منابع آب، کم‌آبی و حکمرانی آب را بررسی می‌کند. | 13 |
| 13 | `justice-rule-of-law` | استقلال قضایی، حاکمیت قانون و دسترسی به عدالت را می‌سنجد. | 15 |
| 14 | `counterterrorism-organized-crime` | تروریسم، جرم سازمان‌یافته و پول‌شویی را بررسی می‌کند. | 15 |
| 15 | `humanitarian-response` | پاسخ بشردوستانه، امداد و آوارگی را ارزیابی می‌کند. | 15 |
| 16 | `tourism` | سیاست گردشگری و درآمد و اثر آن را بررسی می‌کند. | 13 |
| 17 | `intellectual-property` | مالکیت فکری، ثبت اختراع و انتقال فناوری را بررسی می‌کند. | 16 |
| 18 | `standards-metrology` | استاندارد، کیفیت و اندازه‌شناسی را بررسی می‌کند. | 15 |
| 19 | `financial-inclusion-insurance` | دسترسی مالی، بیمه و خرد‌مالی را ارزیابی می‌کند. | 15 |
| 20 | `social-protection` | یارانهٔ نقدی، رفاه اجتماعی و شبکهٔ حمایتی را بررسی می‌کند. | 15 |
| 21 | `rural-development` | توسعهٔ روستایی و معیشت روستا را بررسی می‌کند. | 14 |
| 22 | `media-policy` | سیاست رسانه، آزادی بیان و تنظیم‌گری رسانه را بررسی می‌کند. | 15 |
| 23 | `cultural-heritage` | میراث فرهنگی و حفاظت از آن را بررسی می‌کند. | 15 |
| 24 | `arctic-antarctic-policy` | سیاست مناطق قطبی را بررسی می‌کند. | 16 |
| 25 | `sports-policy` | سیاست ورزش و رویدادهای ورزشی را بررسی می‌کند. | 16 |
| 26 | `religious-affairs-religious-cohesion` | امور دینی و همزیستی ادیان و مذاهب را بررسی می‌کند. | 16 |
| 27 | `drug-policy` | سیاست مواد مخدر و کاهش آسیب را بررسی می‌کند. | 16 |
| 28 | `prisons-corrections` | زندان، مجازات جایگزین و بازپروری را بررسی می‌کند. | 16 |
| 29 | `elections-democratic-governance` | انتخابات و حکمرانی مشارکتی را بررسی می‌کند. | 15 |
| 30 | `arms-control` | کنترل تسلیحات و منع اشاعه را بررسی می‌کند. | 11 |
| 31 | `climate-policy` | سیاست اقلیمی، انتشار کربن و سازگاری را بررسی می‌کند. | 7 |
| 32 | `competition-antitrust` | انحصار و رقابت در بازار را بررسی می‌کند. | 11 |
| 33 | `critical-minerals-mining` | معدن و مواد معدنی حیاتی را بررسی می‌کند. | 10 |
| 34 | `customs-trade-facilitation` | گمرک، تعرفه و تسهیل تجارت را بررسی می‌کند. | 13 |
| 35 | `cyber-digital-sovereignty` | امنیت سایبری و حاکمیت دیجیتال را بررسی می‌کند. | 7 |
| 36 | `debt-restructuring` | بازسازی و تجدید ساختار بدهی را بررسی می‌کند. | 13 |
| 37 | `defense-strategy` | راهبرد دفاعی و بودجهٔ دفاع را بررسی می‌کند. | 7 |
| 38 | `education-human-capital` | آموزش، دانشگاه و سرمایهٔ انسانی را بررسی می‌کند. | 7 |
| 39 | `energy-security-transition` | امنیت انرژی، برق، گاز و گذار انرژی را بررسی می‌کند. | 7 |
| 40 | `financial-regulation` | نظارت بانکی و ثبات مالی را بررسی می‌کند. | 6 |
| 41 | `food-agriculture-security` | امنیت غذایی و کشاورزی را بررسی می‌کند. | 7 |
| 42 | `health-security` | نظام سلامت و آمادگی در برابر همه‌گیری را بررسی می‌کند. | 7 |
| 43 | `housing-urbanization` | مسکن و شهرنشینی را بررسی می‌کند. | 8 |
| 44 | `labor-employment` | بازار کار، اشتغال و دستمزد را بررسی می‌کند. | 8 |
| 45 | `maritime-ocean-policy` | سیاست دریایی، بنادر و کشتیرانی را بررسی می‌کند. | 11 |
| 46 | `migration-diaspora` | مهاجرت، فرار مغزها و دیاسپورا را بررسی می‌کند. | 9 |
| 47 | `nuclear-policy` | سیاست هسته‌ای را بررسی می‌کند. | 11 |
| 48 | `offensive-sanctions-design` | طراحی ابزارهای فشار و تحریم متقابل را بررسی می‌کند. | 13 |
| 49 | `procurement-integrity` | سلامت مناقصه و خرید دولتی را بررسی می‌کند. | 13 |
| 50 | `public-administration-reform` | اصلاح ساختار اداری دولت را بررسی می‌کند. | 9 |
| 51 | `public-diplomacy` | دیپلماسی عمومی و تصویر کشور را بررسی می‌کند. | 10 |
| 52 | `sovereign-wealth-fund` | صندوق ثروت ملی و مدیریت آن را بررسی می‌کند. | 9 |
| 53 | `space-policy` | سیاست فضایی و ماهواره را بررسی می‌کند. | 10 |
| 54 | `statistics-data-infrastructure` | کیفیت آمار رسمی و زیرساخت داده را بررسی می‌کند. | 8 |
| 55 | `tech-ai-governance` | حکمرانی فناوری و هوش مصنوعی را بررسی می‌کند. | 8 |
| 56 | `telecommunications-digital-infrastructure` | مخابرات، اینترنت و زیرساخت دیجیتال را بررسی می‌کند. | 13 |
| — | `china-watershed-afforestation` (کتابخانه) | نمونه‌های چین در آبخیزداری و جنگل‌کاری برای مقایسه (فقط فاز ۳). | — |
<!-- MODULES:END -->

## Repository layout

```text
SKILL.md                  Master orchestrator (≤ 28 KB)
manifest.yaml             registry: modules, triggers, owned tags, settings, sha256
manifest.index.yaml       derived compact index (≤ 8 KB), read first
modules/<name>/           MODULE.md + references.md
libraries/                Phase-3 benchmark library (no tags)
references/master/        normative texts for contract, confidence, utility, gate…
scripts/                  route, validators, confidence, utility test, gate, renderer
presets/ data_packs/      objective-vector presets, data-pack placeholder
tests/unit/               pytest suite      tests/golden/  golden cases 0–6
docs/                     RUNTIMES.md, upgrade notes
```

## Tests

```bash
pip install -r requirements-dev.txt
python -m pytest -q tests/unit
```
Golden cases: `golden-1` semiconductor guarantee, `golden-2` contract + benchmark, `golden-3` quick budget scan (Persian), `golden-4` DEFER on irreversible + bad data, `golden-5` concept genealogy, `golden-6` FRAGILE verdict. See [`tests/README.md`](tests/README.md).

## Adding a module

Create `modules/<name>/MODULE.md` (template: `references/master/module_template.md`), add a manifest entry, then:
```bash
python scripts/build_manifest.py --write-hashes --write-index --readme
python scripts/validate_manifest.py --strict
```
No edit to the Master is needed. Tags must be unique across modules.

## Citation & license

Cite via [`CITATION.cff`](CITATION.cff). MIT © 2026 AcidRiver. Vazirmatn font under OFL. History: [`CHANGELOG.md`](CHANGELOG.md).
