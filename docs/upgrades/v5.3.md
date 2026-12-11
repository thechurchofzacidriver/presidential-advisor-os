# ارتقای 5.2.0 → 5.3.0: Mode Router

نسخهٔ اصلاح‌شدهٔ سند «ارتقای usability». موارد زیر نسبت به سند اولیه عمداً تغییر کرد:

| سند اولیه | اجرا شده | دلیل |
|---|---|---|
| ماژول‌های `triage` و `decision-memo` | فاز ۰ و §10 خود Master | چنین ماژول‌هایی وجود ندارند |
| fallback به triage + memo | `ROUTER_FALLBACK` (توقف و پرسش) | قاعدهٔ «حدس نزن» و non-goal «جایگزین قضاوت نیست» |
| فیلد جدید `trigger_phrases` | عبارت‌های فارسی در همان `triggers` | یک منبع حقیقت برای routing |
| manifest به‌شکل dict | همان فهرست `- name:` | حفظ ساختار و اعتبارسنجی |
| «فوری» تریگر حالت سریع | حذف | با `urgency` فاز ۰ تداخل دارد |
| تشخیص حالت از کل پرامپت | فقط از درخواست کاربر | واژهٔ «خلاصه» در متن سند نباید حالت را عوض کند |
| ممو یک‌صفحه‌ای بدون Gate | `QUICK_SCAN` + Quick Gate (۱۲ بند) | QG کامل همیشه DRAFT_INCOMPLETE می‌داد؛ شواهد، falsifier و dissent حفظ شد |
| CLI جدید `--input/--format/--out` | اضافه شد، CLI قبلی هم کار می‌کند؛ پیش‌فرض HTML | §10.1 به CLI قبلی وابسته است |
| `allowed-tools` محدود | اضافه نشد | محدودیت ابزار، انتشار artifact و ارسال فایل در §10.1 را می‌بست |
| `requires_tools` / `outputs` / `internal` برای هر ماژول | اضافه نشد | هیچ‌جا مصرف نمی‌شوند |
| `pytest -q` بعد از هر فاز / commit فازبه‌فاز | `tests/test_os.py` (۲۰ تست) | تست pytest وجود نداشت؛ اسکیل مخزن git ندارد |

## تغییرات
- `manifest.yaml`: `mode_router`، `quick_mode`؛ `user_description` فارسی و تریگرهای فارسی برای ۵۵ ماژول و ۱ کتابخانه.
- `SKILL.md`: §0 Mode Router، قرارداد خروجی دو حالت، Quick Gate، سطر `MODE` در سرصفحه، §10.1 و §12.
- `scripts/render_memo.py`: `--format html|md|checklist|pdf|docx|pptx`؛ نبود وابستگی → exit 3 با پیام فارسی؛ ممو ناقص برای چک‌لیست → exit 2.
- `scripts/select_mode.py`: پیاده‌سازی مرجع انتخاب حالت و سقف ۵ ماژول.
- `tests/test_os.py`، `tests/golden/quick-mode-scenarios.md`، Quick Start در README.

## برگشت
`mode_router: false` → همیشه حالت کامل، مثل 5.2.0.
