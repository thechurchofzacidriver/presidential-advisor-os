# 🏛️ Sovereign Governance OS
**نسخه:** 5.3.0 (Mode Router: اسکن سریع + تحلیل کامل)
**معماری:** Master Orchestrator + ۵۶ ماژول مستقل + ۱ کتابخانه benchmark + رجیستری مرکزی (`manifest.yaml`)
**مخاطب:** عامل‌های LLM پیشرفته (Claude / Kimi / Grok و ...)

---

## در ۳ دقیقه شروع کنید

1. سند (لایحه، طرح، قرارداد، بخشنامه) را پیوست کنید.
2. بنویسید: «به‌صورت سریع ریسک بدهی این لایحه را بررسی کن.»
3. خروجی: یک ممو یک‌صفحه‌ای (`QUICK_SCAN`) + چک‌لیست ۵ اقدام، به‌علاوهٔ HTML طراحی‌شده.
4. برای تحلیل عمیق بنویسید: «تحلیل کامل بده.» (همهٔ فازها، تیم قرمز، آزمون مطلوبیت مخالف، تبارشناسی مفاهیم)

**انتخاب حالت** (SKILL.md §0): «سریع»، «خلاصه»، «quick» → اسکن سریع. «تحلیل کامل»، «مموی رسمی» یا هر درخواست مبهم → کامل. «فوری» حالت را عوض نمی‌کند؛ فقط فوریت سند را ثبت می‌کند. حالت فقط از درخواست شما خوانده می‌شود، نه از متن سند. برگشت به رفتار قبلی: `mode_router: false` در `manifest.yaml`.

**خروجی‌ها:**
```bash
python3 scripts/render_memo.py memo.md -o memo.html          # پیش‌فرض، بدون وابستگی
python3 scripts/render_memo.py memo.md -f checklist          # چک‌لیست ۵ تا ۱۰ اقدام
python3 scripts/render_memo.py memo.md -f pdf|docx|pptx      # اختیاری: weasyprint / python-docx / python-pptx
python3 scripts/select_mode.py "خلاصه بده" --doc doc.md      # بررسی انتخاب حالت و ماژول‌ها
python3 -m pytest -q tests/                                  # تست‌ها
```
توضیح ارتقا: `docs/UPGRADE.md`.

---

## ساختار

```text
Sovereign-Governance-OS/
├── SKILL.md                 ← Master Orchestrator (presidential-advisor-os)
├── scripts/render_memo.py   ← تبدیل ممو به HTML / checklist / pdf / docx / pptx
├── scripts/select_mode.py   ← پیاده‌سازی مرجع انتخاب حالت (quick/full)
├── docs/UPGRADE.md          ← شرح ارتقای 5.3
├── assets/fonts/            ← وزیرمتن (OFL) برای خروجی
├── plain_language.yaml      ← واژه‌های خواننده‌پسند: اطمینان، حکم، واژه‌نامه (§10.2)
├── objective_vector.yaml    ← بردار مطلوبیت هدف (وزن‌های تصمیم‌گیر؛ در Phase 0 خوانده می‌شود)
├── manifest.yaml            ← رجیستری مرکزی: ماژول‌ها، triggerها، تگ‌های مالکیت‌دار، digest
├── README.md                ← همین فایل
├── modules/
│   └── <module-name>/
│       ├── MODULE.md         ← رویه اجرا + واژگان کنترل‌شده + قرارداد YAML
│       └── references.md    ← تئوری عمیق، فرمول‌ها، چارچوب‌ها (فقط در صورت نیاز خوانده می‌شود)
├── libraries/
│   └── <library-name>/      ← کتابخانه benchmark برای فاز ۳ (بدون تگ)
└── tests/
    ├── golden/              ← تست‌های طلایی OS
    └── policy-space-auditor-drafts/   ← پیش‌نویس‌های بازبینی‌نشده (مرجع نیستند)
```

۱۱ ماژول (۱۰ ماژول اصلی + `policy-space-auditor`): `macro-fiscal-dsa`، `monetary-trilemma`، `industrial-diagnostics`، `nexus-cge-engine`، `geopolitical-risk`، `legal-constitutional-engine`، `political-economy-engine`، `strategic-narrative-control`، `demographic-cohesion-engine`، `crisis-black-swan-engine`.

---

## تازه‌های نسخه ۵.۲ — لایهٔ زبان ساده

| موضوع | قبل | حالا |
|---|---|---|
| خوانندهٔ عام | یادداشت فقط برای متخصص | بخش ۰ «به زبان ساده» (۶ خط، بدون کد و فرمول) پیش از جمع‌بندی |
| واژه‌های فنی | کد برچسب و فرمول بدون توضیح | برچسب فارسی + کد داخل پرانتز؛ هر اصطلاح در بخش ۱۰ «واژه‌نامه» |
| اطمینان | فقط عدد و HIGH/MEDIUM/LOW | به کلمه («کم‌اطمینان») + مهم‌ترین دلیل بالاتر نبودن |
| بخش‌ها | مستقیم جدول | هر بخش ۲ تا ۹ با یک سطر «به زبان ساده:» شروع می‌شود |
| کنترل کیفیت | ۲۰ مورد | ۲۲ مورد؛ QG22 (بحرانی) می‌پاید که ساده‌نویسی ادعا یا قطعیت تازه نسازد |
| خروجی | بخش ۱ قرمز | بخش ۰ کارت درشت عاجی با قاب طلایی؛ واژه‌نامه خاکستری آرام |

نمونهٔ کامل: `tests/golden/memo-china-edu-justice.md`

## چه چیزی نسبت به نسخه ۲ عوض شد

| موضوع | قبل | حالا |
|---|---|---|
| مسیریابی | جدول ثابت داخل Master | Master در هر اجرا `manifest.yaml` را می‌خواند؛ افزودن ماژول = یک پوشه + یک ورودی manifest (اصل Open/Closed) |
| مالکیت تگ | تگ‌ها پراکنده | هر تگ دقیقاً یک مالک دارد؛ ۴ تگ فرا‌بخشی فقط توسط Master استخراج می‌شود |
| اجرای قرارداد | فقط توصیه | خروجی بدون `confidence`/`evidence` یا با تگ غیرمجاز **رد می‌شود و ماژول مجبور به retry است** (حداکثر ۲ بار) |
| زنجیره ماژول‌ها | دستی | اگر ماژول A از طریق `linkages` به B اشاره کند، B خودکار فراخوانی می‌شود؛ حداکثر ۲ hop و جلوگیری از حلقه |
| فازهای ۰، ۳، ۴، ۶ | چند بولت | ساختار الزامی: Triage Record، معیارهای Benchmarking، جدول Red Team و Pre-Mortem، چک‌لیست ۱۵‌گانه Quality Gate |
| اطمینان کلی | برچسب دلخواه | فرمول ریاضی: میانگین وزنی ماژول‌ها × جریمه تناقض، شکاف داده، ماژول ناموفق، لینک حل‌نشده، فرض شکننده |
| تئوری | داخل SKILL.md | منتقل شد به `references.md` تا SKILL.md فقط رویه اجرا باشد |
| ماژول‌های داخلی | قابل trigger خودکار | `description` همه با `INTERNAL MODULE — do not auto-trigger; invoke only via @presidential-advisor-os.` شروع می‌شود |
| سلب مسئولیت | ضمنی | `system_flag` اجباری در خروجی `legal-constitutional-engine` و `geopolitical-risk` و بازنشر کلمه‌به‌کلمه در Section 9 ممو |

---

## نسخه ۳٫۱: دو اسکیل الحاقی

| اسکیل | نقش در سیستم | جایگاه |
|---|---|---|
| `policy-space-auditor` | **ماژول یازدهم**، حسابرسی در سطح متن قرارداد (JV، FDI، توافق تجاری، بسته مشوق). شش تگ دارد: `BLIND_FORCE_MAJEURE`، `SCREWDRIVER_TRAP`، `PAYMENT_CHANNEL_POISON`، `LIBERALIZATION_WITHOUT_SHIELD`، `BLIND_PROTECTION`، `UNCAPPED_REPATRIATION`. خروجی اختیاری `negotiation_package` (بسته دسترسی در ازای تعهد) را Master در بخش‌های ۶ تا ۸ ممو ادغام می‌کند. | `modules/policy-space-auditor/` (مراجع فارسی اصلی بدون تغییر در `references/`) |
| `china-watershed-afforestation` | **کتابخانه benchmark** برای فاز ۳، نه ماژول تحلیلی: تگ ندارد و `module_output` برنمی‌گرداند. موردها با پیش‌نیاز نهادی و «سایه‌ی موفقیت» وارد جدول معیارهای فاز ۳ می‌شوند. | `libraries/china-watershed-afforestation/` و بخش `libraries` در manifest |

**یکپارچه‌سازی نظم شواهد:** برچسب‌های E1 تا E4 اسکیل حسابرس با قرارداد YAML نگاشت شدند: E1 = شاهد `document/computed`، E2 = شاهد دارای `as_of`، E3 = `assumptions`، E4 = `data_gaps`. داده‌ی عکس لحظه‌ای (وضعیت گلوگاه، تحریم، پرونده WTO) هرگز به‌تنهایی پشتوانه‌ی تگ نیست؛ فقط تقویت‌کننده است. وضعیت برچسب‌های کتابخانه‌ی چین (`تأییدشده / گزارش‌شده / نیاز به تأیید`) تعیین می‌کند چگونه نقل شوند. خط «Evidence mix» به بخش ۹ ممو اضافه شد (اطلاعاتی؛ امتیاز اطمینان را تغییر نمی‌دهد).

## نحوه استفاده

1. `SKILL.md` اصلی (Master) و `manifest.yaml` را در دسترس مدل بگذارید.
2. سند ملی یا طرح وزارتخانه را بدهید. Master به ترتیب این کارها را انجام می‌دهد: خواندن manifest ← Triage (فاز ۰) ← Router ← فازهای ۱ تا ۵ ← محاسبه اطمینان ← Quality Gate ← **Presidential Decision Memo**.
3. هر ماژول فقط وقتی فعال می‌شود که Master (یا زنجیره linkage) آن را فراخوانی کند. `references.md` فقط وقتی خوانده می‌شود که ماژول به تئوری عمیق نیاز دارد.
4. اگر ماژولی در دسترس نباشد، Master آن را `SIMULATED` اجرا می‌کند (سقف اطمینان ۰٫۷۰) و در Limitations اعلام می‌کند.

## افزودن ماژول جدید

1. پوشه `modules/<name>/` با `MODULE.md` و `references.md` بسازید (الگوی بخش ۱۱ در SKILL.md اصلی).
2. `description` را با عبارت ضدتریگر شروع کنید.
3. یک ورودی به `manifest.yaml` اضافه کنید: `name`، `path`، `references`، `triggers`، `owned_tags`، `digest`، و در صورت نیاز `required_fields`.
4. تگ‌های جدید نباید در هیچ ماژول دیگر یا در `master_owned_tags` تکرار شوند؛ در غیر این صورت Master با `MANIFEST_INVALID` متوقف می‌شود. نیازی به ویرایش Master نیست.

## اصول طراحی

- **قرارداد سخت‌گیرانه YAML** با فیلد `supports` برای نگاشت هر تگ به شاهدش.
- **واژگان کنترل‌شده**؛ ساخت تگ جدید توسط عامل ممنوع است.
- **ممنوعیت‌ها:** اختراع عدد، لحن بوروکراتیک، قطعیت بدون شاهد، سرکوب dissent، ویرایش خروجی ماژول توسط Master.
- **عدم‌قطعیت صریح:** کمبود داده ← `INSUFFICIENT_EVIDENCE` (ماژول `status` را گزارش می‌کند و Master تگ را استخراج می‌کند).
- ثابت‌های فرمول اطمینان پیش‌فرض‌های تنظیمی (heuristic) هستند، نه برآورد تجربی؛ فقط در Master تغییر می‌کنند.

## تست طلایی

در `tests/golden/` دو تست هست. تست اول (`golden-1-semiconductor-guarantee-peg.md`) یک سناریوی خیالی کامل است (تست دوم قرارداد + کتابخانه را می‌آزماید؛ پوشه‌ی `tests/policy-space-auditor-drafts/` فقط پیش‌نویس بازبینی‌نشده است، `tests/README.md` را ببین): یارانه نیمه‌هادی با ضمانت دولتی خارج از بودجه در رژیم ارز ثابت. مسیریابی، تگ‌های فعال و غیرفعال، یک رد/retry قرارداد، محاسبه اطمینان و ممو نهایی را نشان می‌دهد و می‌تواند به عنوان تست رگرسیون استفاده شود.
