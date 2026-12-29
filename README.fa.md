<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="1120" alt="Papilio Cache">
  </picture>
  <h1>Papilio Cache</h1>
</div>

[English](README.md) · [راهنما](docs/README.md) · [معماری](ARCHITECTURE.md) · [مشارکت](CONTRIBUTING.md) · [امنیت](SECURITY.md) · [MIT](LICENSE)

کش تکی و گروهی، ابطال داده‌های تغییرکرده و ترکیب کش حافظه و Redis.

به‌صورت مستقیم از کش استفاده کنید یا آن را به Cache متصل کنید. در خواندن گروهی فقط کلیدهای ناموجود دریافت می‌شوند.

## نصب از کد محلی

پایتون >=3.11 · دستور را از ریشهٔ مخزن در یک محیط مجازی اجرا کنید.

```sh
python -m pip install ".[memory]"
```

برای نمونهٔ زیر • `memory`

## نمونه

```python
from papilio_cache.memory import MemoryCache

cache = MemoryCache(max_entries=16)
cache.set("count", 0)
assert cache.get("count") == 0
```

## امکانات اختیاری

`memory`, `redis`, `redis-json`, `layered`, `dishka`

نمونهٔ نصب

```sh
python -m pip install ".[dishka]"
```

## بسته‌های مرتبط

[`papilio-redis`](https://github.com/PapilioAPI/papilio-redis) · [همهٔ بسته‌های Papilio](https://github.com/PapilioAPI/papilio/blob/main/README.fa.md#ابزارهای-اکوسیستم)

[راهنمای استفاده و تنظیمات](docs/README.md) · [GitHub Issues](https://github.com/PapilioAPI/papilio-cache/issues)
