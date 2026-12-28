# Papilio Cache examples

> Development checkout · [Install from source](../README.md#install-from-source) first. Use the matching checkout for any Papilio package named in the examples.

## Quickstart

Install the memory extra from PyPI. No Redis server is needed for this example.

```sh
python -m pip install 'papilio-cache[memory]'
```

Save the following as `example.py` and run `python example.py`. It prints `42`.

```python
from datetime import timedelta

from papilio_cache.memory import MemoryCache

cache = MemoryCache[int](max_entries=100, ttl=timedelta(seconds=30))
cache.set("answer", 42)
print(cache.get("answer"))
```

For async services, the [modular Redis quickstart](https://github.com/amupouya/papilio-cache/blob/main/docs/papilio-redis.md)
shows one-time startup setup, a cached read, and invalidation after a write.
Use [the Redis API](https://github.com/amupouya/papilio-cache/blob/main/docs/redis-cache.md) for typed values and bulk commands.

## Performance

On local Redis, the single-key miss had **28% lower median latency** than
py-cachify 3.3.0. In the 32-key lookup with 16 misses, the grouped API made
one loader call instead of 16. The [benchmark report](https://github.com/amupouya/papilio-cache/blob/main/benchmarks/README.md)
has the charts, raw measurements, and reproduction commands.

## Project

Powered by [Papilio Redis](https://pypi.org/project/papilio-redis/),
[cachetools](https://github.com/tkem/cachetools), and
[async-lru](https://github.com/aio-libs/async-lru).
See [Contributing](https://github.com/amupouya/papilio-cache/blob/main/CONTRIBUTING.md) to run tests or make a change.
