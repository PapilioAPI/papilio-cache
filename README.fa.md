<div align="center" dir="rtl">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="540" alt="Papilio Cache">
  </picture>
  <h1>Papilio Cache</h1>
  <p dir="ltr">
    <a href="https://github.com/PapilioAPI/papilio-cache/blob/main/CHANGELOG.md"><img alt="Repository version 0.1.0" src="https://img.shields.io/badge/version-0.1.0-2458B8"></a>
    <a href="https://pypi.org/project/papilio-cache/"><img alt="PyPI" src="https://img.shields.io/pypi/v/papilio-cache?color=2458B8"></a>
    <a href="https://t.me/papilio_framework"><img alt="Papilio Telegram channel" src="https://img.shields.io/badge/Telegram-Papilio-26A5E4?logo=telegram&amp;logoColor=white"></a>
    <a href="https://pypi.org/project/papilio-cache/"><img alt="Python 3.11+" src="https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&amp;logoColor=white"></a>
    <a href="https://github.com/PapilioAPI/papilio-cache/blob/main/LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-7C3AED"></a>
  </p>
  <p>
    <a href="https://github.com/PapilioAPI/papilio-cache/tree/main/docs">مستندات</a> ·
    <a href="https://github.com/PapilioAPI/papilio-cache/releases">انتشارها</a> ·
    <a href="https://github.com/PapilioAPI/papilio-cache/blob/main/CHANGELOG.md">تغییرات</a> ·
    <a href="https://github.com/PapilioAPI/papilio-cache/blob/main/CONTRIBUTING.md">مشارکت</a> ·
    <a href="https://github.com/PapilioAPI/papilio-cache/issues">گزارش مشکل</a> ·
    <a href="https://github.com/PapilioAPI/papilio-cache/blob/main/README.md">English</a>
  </p>
</div>

<div dir="rtl">

کش تکی و گروهی، ابطال داده‌های تغییرکرده و ترکیب کش حافظه و Redis.

به‌صورت مستقیم از کش استفاده کنید یا آن را به Cache متصل کنید. در خواندن گروهی فقط کلیدهای ناموجود دریافت می‌شوند.

## نصب

<div dir="ltr">

```sh
python -m pip install "papilio-cache[memory]"
```

</div>

## نمونهٔ استفاده

صفر می‌تواند مقدار واقعی شمارنده باشد. فقط وقتی نتیجه MISSING است مقدار را از پایگاه داده بخوانید.

<div dir="ltr">

```python
from datetime import timedelta

from papilio_cache.memory import MISSING, MemoryCache

cache = MemoryCache[int](max_entries=128, ttl=timedelta(minutes=5))
cache.set("count", 0)
assert cache.get("count") == 0
assert cache.get("unknown") is MISSING
assert cache.get("unknown", default=0) == 0
```

</div>

## امکانات اختیاری

`memory`, `redis`, `redis-json`, `layered`, `dishka`

<div dir="ltr">

```sh
python -m pip install "papilio-cache[dishka]"
```

</div>

## بسته‌های مرتبط

[`papilio-redis`](https://github.com/PapilioAPI/papilio-redis) · [همهٔ بسته‌های Papilio](https://github.com/PapilioAPI/papilio/blob/main/README.fa.md#ابزارهای-اکوسیستم)

## مجوز

کد این پروژه با [مجوز MIT](https://github.com/PapilioAPI/papilio-cache/blob/main/LICENSE) منتشر می‌شود.

---

[معماری](https://github.com/PapilioAPI/papilio-cache/blob/main/ARCHITECTURE.md) · [مشارکت](https://github.com/PapilioAPI/papilio-cache/blob/main/CONTRIBUTING.md) · [امنیت](https://github.com/PapilioAPI/papilio-cache/blob/main/SECURITY.md)

</div>
