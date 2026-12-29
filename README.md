<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="540" alt="Papilio Cache">
  </picture>
  <h1>Papilio Cache</h1>
  <p dir="ltr">
    <a href="https://github.com/PapilioAPI/papilio-cache/blob/main/CHANGELOG.md"><img alt="Repository version 0.0.1" src="https://img.shields.io/badge/version-0.0.1-2458B8"></a>
    <a href="https://pypi.org/project/papilio-cache/"><img alt="PyPI" src="https://img.shields.io/pypi/v/papilio-cache?color=2458B8"></a>
    <a href="https://t.me/papilio_framework"><img alt="Papilio Telegram channel" src="https://img.shields.io/badge/Telegram-Papilio-26A5E4?logo=telegram&amp;logoColor=white"></a>
    <a href="https://pypi.org/project/papilio-cache/"><img alt="Python 3.11+" src="https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&amp;logoColor=white"></a>
    <a href="https://github.com/PapilioAPI/papilio-cache/blob/main/LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-7C3AED"></a>
  </p>
  <p>
    <a href="https://github.com/PapilioAPI/papilio-cache/tree/main/docs">Documentation</a> ·
    <a href="https://github.com/PapilioAPI/papilio-cache/releases">Releases</a> ·
    <a href="https://github.com/PapilioAPI/papilio-cache/blob/main/CHANGELOG.md">Changelog</a> ·
    <a href="https://github.com/PapilioAPI/papilio-cache/blob/main/CONTRIBUTING.md">Contributing</a> ·
    <a href="https://github.com/PapilioAPI/papilio-cache/issues">Issues</a> ·
    <a href="https://github.com/PapilioAPI/papilio-cache/blob/main/README.fa.md">فارسی</a>
  </p>
</div>

Cache individual and batched reads, invalidate changed values and compose memory and Redis backends.

Use a backend directly or bind it to a Cache. Batch decorators fetch missing keys together and preserve the caller’s item order.

## Installation

```sh
python -m pip install "papilio-cache[memory]"
```

## Quickstart

A cached count of zero is a hit. Compare with MISSING to decide whether to read from the database.

```python
from datetime import timedelta

from papilio_cache.memory import MISSING, MemoryCache

cache = MemoryCache[int](max_entries=128, ttl=timedelta(minutes=5))
cache.set("count", 0)
assert cache.get("count") == 0
assert cache.get("unknown") is MISSING
assert cache.get("unknown", default=0) == 0
```

## Optional features

`memory`, `redis`, `redis-json`, `layered`, `dishka`

```sh
python -m pip install "papilio-cache[dishka]"
```

## Related packages

[`papilio-redis`](https://github.com/PapilioAPI/papilio-redis) · [All Papilio packages](https://github.com/PapilioAPI/papilio#explore-the-ecosystem)

## License

This project is distributed under the [MIT License](https://github.com/PapilioAPI/papilio-cache/blob/main/LICENSE).

---

[Architecture](https://github.com/PapilioAPI/papilio-cache/blob/main/ARCHITECTURE.md) · [Contributing](https://github.com/PapilioAPI/papilio-cache/blob/main/CONTRIBUTING.md) · [Security](https://github.com/PapilioAPI/papilio-cache/blob/main/SECURITY.md)
