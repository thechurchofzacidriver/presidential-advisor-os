# tests/

## unit/ — pytest (CI)
`python -m pytest -q tests/unit` — scripts, contract validator, v5.3 compatibility, and data-driven golden checks (`test_golden.py` reads each `golden/*/expected.yaml`).

## golden/ — تست‌های طلایی (همه خیالی: جمهوری آلدوریا)
| پوشه | چه چیزی را می‌آزماید |
|---|---|
| `golden-0-edu` | ممو واقعی کتاب آموزش (فقط رندر چک‌لیست؛ در Pages منتشر نمی‌شود) |
| `golden-1-semiconductor` | ممو کامل v3؛ مسیریابی و اطمینان ۰٫۵۲؛ گیت v6 عمداً DRAFT_INCOMPLETE |
| `golden-2-contract` | قرارداد + کتابخانهٔ benchmark |
| `golden-3-budget-quick` | اسکن سریع فارسی؛ گیت ۱۲/۱۲؛ اطمینان ۰٫۶۶ |
| `golden-4-defer` | دادهٔ ناسازگار + برگشت‌ناپذیر → DEFER و ممو کوتاه |
| `golden-5-genealogy` | تعریف متعارض «فقر» و اعتبارسنجی تبارشناسی (G2، G4) |
| `golden-6-fragile` | آزمون مطلوبیت: FRAGILE، λ*=0.136، k*=sovereignty؛ گیت ۲۳/۲۳ |

## eval/ — ارزیابی دستی خروجی مدل (خارج از CI)

## policy-space-auditor-drafts/ — پیش‌نویس‌های بازبینی‌نشده (مرجع نیستند)
سه خروجی تست اسکیل مستقل `policy-space-auditor` به‌علاوه `REVIEW-NOTES.md`. خود یادداشت می‌گوید: سازنده هم تست را نوشته و هم اجرا کرده، درصدهای توزیع شواهد تخمینی‌اند، داده‌های ژئواکونومیک (هرمز، باب‌المندب، اوره، آرژانتین، مکزیک) تأیید مستقل نشده‌اند و graderها فقط placeholder هستند.
- **به‌عنوان نمونه‌ی درست یا منبع واقعیت استفاده نشوند.**
- فقط برای عیب‌یابی و بازنویسی ورودی‌های تست کاربرد دارند.
- قالب آن‌ها قالب مستقل اسکیل است (۱۱ بخش فارسی)، نه ممو OS.
