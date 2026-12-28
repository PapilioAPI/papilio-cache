<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="540" alt="Papilio Cache">
  </picture>
  <h1>Papilio Cache</h1>
</div>

[فارسی](README.fa.md) · [Guides](docs/README.md) · [Architecture](ARCHITECTURE.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)

Cache individual and batched reads, invalidate changed values and compose memory and Redis backends.

Use a backend directly or bind it to a Cache. Batch decorators fetch missing keys together and preserve the caller’s item order.

## Install from source

Development build • Python >=3.11. Run in a virtual environment from the repository root.

```sh
python -m pip install ".[memory]"
```

For the example below • `memory`

## Example

```python
from papilio_cache.memory import MemoryCache

cache = MemoryCache(max_entries=16)
cache.set("count", 0)
assert cache.get("count") == 0
```

## Optional features

`memory`, `redis`, `redis-json`, `layered`, `dishka`

Example installation

```sh
python -m pip install ".[dishka]"
```

[Usage and configuration](docs/README.md) · [GitHub Issues](https://github.com/PapilioAPI/papilio-cache/issues)
