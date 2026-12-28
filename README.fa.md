<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="540" alt="Papilio Cache">
  </picture>
  <h1>Papilio Cache</h1>
</div>

[English](README.md) · [راهنما](docs/README.md) · [معماری](ARCHITECTURE.md) · [مشارکت](CONTRIBUTING.md) · [امنیت](SECURITY.md) · [MIT](LICENSE)

کش تکی و گروهی، ابطال داده‌های تغییرکرده و ترکیب کش حافظه و Redis.

به‌صورت مستقیم از کش استفاده کنید یا آن را به Cache متصل کنید. در خواندن گروهی فقط کلیدهای ناموجود دریافت می‌شوند.

## نصب از سورس

نسخهٔ توسعه • پایتون >=3.11. در محیط مجازی و از ریشهٔ مخزن اجرا کنید.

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

[راهنمای استفاده و تنظیمات](docs/README.md) · [GitHub Issues](https://github.com/PapilioAPI/papilio-cache/issues)
