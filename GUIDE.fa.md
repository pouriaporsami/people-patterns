# Workforce exits

فایل index.html را مستقیم در مرورگر باز کن.

فایل run.py را از قسمت ساخت ورودی دنبال کن. داخل پوشه پروژه پس از نصب پایتون ۳٫۱۲ و ساخت محیط مجازی، python -m pip install -r requirements.txt و سپس python run.py را اجرا کن. در analysis.sql نام ستون‌ها و ترتیب گروه‌بندی را با results.csv تطبیق بده. اعداد metrics.json مربوط به داده مصنوعی هستند. برای کنترل تکرارپذیری python test_report.py را بزن.

## تمرین جلسه مصاحبه

تعداد خروج را بر جمعیت ابتدای دوره تقسیم کن. با حذف گروه کوچک نتیجه چه تغییری می‌کند؟ توضیح بده چرا همبستگی دلیل علت نیست.

## ارائه در ۹۰ ثانیه

ابتدا مسئله را با یک مثال بیان کن، مسیر بالا را نشان بده و به یک تصمیم فنی و محدودیتش اشاره کن. بعد کد همان قسمت را باز کن. تغییر شخصی خودت را جدا از کار تولیدشده با کمک هوش مصنوعی معرفی کن.

**سؤال پیشنهادی کارفرما** — Which departments show the largest difference in exit rates by overtime status?

**نکته برای پاسخ انگلیسی** — A fixed cohort of employees is followed for one year. Overtime is a synthetic flag measured at entry. Group differences are descriptive and cannot support personnel decisions.

**معیار بازبینی** — Run twice with identical input and verify the same CSV and metrics. Try the filter in the saved report.

**نتیجه اجرای نمونه** — Cohort = 1200 | Exits = 148 | Exit rate = 12.3%. Synthetic example only.
