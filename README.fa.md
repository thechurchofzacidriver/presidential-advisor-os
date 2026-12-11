<p align="center"><img src="docs/assets/banner.png" alt="Sovereign Governance OS" width="100%"></p>

# 🏛️ Sovereign Governance OS

> **وضعیت: آزمایشی.** رابط‌ها و قرارداد ماژول‌ها ممکن است بین نسخه‌های فرعی تغییر کند. · [English](README.md)

اسکیلی برای عامل‌های هوش مصنوعی که سندهای سطح ملی (لایحهٔ بودجه، برنامهٔ توسعه، بخشنامهٔ بانک مرکزی، قرارداد سرمایه‌گذاری) را بررسی می‌کند و یک **ممو تصمیم برای رئیس‌جمهور** با عدم‌قطعیت صریح تحویل می‌دهد. Master سند را از راه `manifest.yaml` به ۵۶ ماژول تخصصی و ۱ کتابخانهٔ benchmark می‌فرستد، قرارداد خروجی YAML را سخت‌گیرانه اجرا می‌کند، صدای مخالف را ثبت می‌کند، تیم قرمز و پیش‌مرگ‌نگاری اجرا می‌کند و حکم را در برابر وزن‌های خود تصمیم‌گیر می‌آزماید. هر بررسی محاسبه‌پذیر را یک اسکریپت انجام می‌دهد، نه ادعای مدل.

> همهٔ مموهای نمونه دربارهٔ کشور خیالی «آلدوریا» هستند. این ابزار تحلیل است، نه توصیهٔ سیاستی.

## سه حالت

| حالت | عبارت درخواست | خروجی | بودجه |
|---|---|---|---|
| `QUICK_SCAN` | «سریع»، «خلاصه»، quick | ممو یک‌صفحه‌ای + چک‌لیست ۵ اقدام، با صدای مخالف | حداکثر ۵ ماژول اصلی، ۱۲ فراخوانی |
| `STANDARD` | «استاندارد»، standard | ممو کامل بدون فاز ۴٫۵ و تبارشناسی | حداکثر ۶ ماژول اصلی، ۲۴ فراخوانی |
| `FULL` (پیش‌فرض) | «تحلیل کامل»، «مموی رسمی» یا درخواست مبهم | همهٔ فازها، تیم قرمز، آزمون مطلوبیت مخالف، تبارشناسی مفاهیم | طبق manifest |

حالت فقط از **درخواست شما** خوانده می‌شود، نه از متن سند. «فوری» حالت را عوض نمی‌کند؛ فقط فوریت را ثبت می‌کند.

## شروع سریع

**Claude:** فایل `presidential-advisor-os.skill` را از [آخرین Release](https://github.com/thechurchofzacidriver/presidential-advisor-os/releases/latest) بگیرید و به‌عنوان اسکیل اضافه کنید. سند را پیوست کنید و بنویسید: «به‌صورت سریع ریسک بدهی این لایحه را بررسی کن.»

**عامل‌های دیگر:** `SKILL.md` و `manifest.index.yaml` را به مدل بدهید؛ جزئیات در [`docs/RUNTIMES.md`](docs/RUNTIMES.md).

**فقط اسکریپت‌ها:**
```bash
pip install -r requirements.txt
python scripts/route.py --doc bill.md "سریع بررسی کن"
python scripts/validate_output.py --module macro-fiscal-dsa --output out.yaml
python scripts/confidence.py run.yaml
python scripts/utility_test.py options.yaml --weights presets/objective_vectors/growth-first.yaml
python scripts/quality_gate.py --memo memo.md --mode full
python scripts/render_memo.py --input memo.md --format html -o memo.html
```
کد خروج: `0` درست · `1` بررسی رد شد · `2` خطای ورودی یا manifest · `3` وابستگی اختیاری نصب نیست.

## معماری

- **مسیریابی با manifest:** Master در هر اجرا `manifest.index.yaml` و در صورت نیاز `manifest.yaml` را می‌خواند. افزودن ماژول یعنی یک پوشه و یک ورودی manifest؛ Master ویرایش نمی‌شود.
- **قرارداد YAML:** هر خروجی ماژول باید `confidence`، `evidence` و تگ‌های مجاز خودش را داشته باشد (C1 تا C8)؛ خروجی ناقص رد می‌شود و ماژول دوباره اجرا می‌شود.
- **مالکیت تگ:** هر تگ دقیقاً یک مالک دارد؛ ۴ تگ فرابخشی فقط با Master است.
- **اطمینان کلی:** میانگین وزنی ماژول‌ها × جریمهٔ تناقض، شکاف داده، ماژول ناموفق، پیوند حل‌نشده و فرض شکننده، با دفتر محاسبه.
- **آزمون طلایی:** هفت پروندهٔ خیالی در `tests/golden/` با `expected.yaml`؛ CI روی Python 3.11.

اگر اسکریپت‌ها اجرا نشوند، ممو برای هر مورد `UNVERIFIED_BY_SCRIPT` می‌نویسد.

## وزن‌های آماده و دادهٔ پایه

- `presets/objective_vectors/`: `stability-first`، `growth-first`، `justice-first`. این‌ها انتخاب ارزشی‌اند و در سرصفحهٔ ممو با `PRESET:<name>` می‌آیند.
- `data_packs/wdi-mini/` جای خالی دادهٔ بانک جهانی است؛ هیچ عددی همراه مخزن نیست و تا پر شدن، پاسخ `DATA_GAP` است.

## ماژول‌ها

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

## ساختار پوشه‌ها

```text
SKILL.md                  Master orchestrator
manifest.yaml             رجیستری: ماژول‌ها، triggerها، تگ‌ها، تنظیمات، sha256
manifest.index.yaml       نمایهٔ فشرده (≤ 8 KB)، اول خوانده می‌شود
modules/<name>/           MODULE.md + references.md
libraries/                کتابخانهٔ benchmark فاز ۳ (بدون تگ)
references/master/        متن‌های مرجع قرارداد، اطمینان، مطلوبیت، گیت کیفیت
scripts/                  مسیریاب، اعتبارسنج‌ها، اطمینان، آزمون مطلوبیت، گیت، رندر
presets/ data_packs/      وزن‌های آماده، جای دادهٔ پایه
tests/unit/ tests/golden/ تست‌ها و پرونده‌های طلایی
docs/                     RUNTIMES.md و یادداشت‌های ارتقا
```

## افزودن ماژول

پوشهٔ `modules/<name>/MODULE.md` را با الگوی `references/master/module_template.md` بسازید، ورودی manifest را اضافه کنید و اجرا کنید:
```bash
python scripts/build_manifest.py --write-hashes --write-index --readme
python scripts/validate_manifest.py --strict
```

## ارجاع و مجوز

ارجاع: [`CITATION.cff`](CITATION.cff). مجوز MIT © 2026 AcidRiver؛ قلم وزیرمتن با OFL. تاریخچه: [`CHANGELOG.md`](CHANGELOG.md).
