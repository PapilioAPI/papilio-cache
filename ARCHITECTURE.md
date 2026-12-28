# Papilio Cache architecture

Cache individual and batched reads, invalidate changed values and compose memory and Redis backends.

## Usage boundary

Use a backend directly or bind it to a Cache. Batch decorators fetch missing keys together and preserve the caller’s item order.

## Package boundary

The repository builds `papilio_cache` from the directory of the same name at the repository root. Start at [the public API](papilio_cache/__init__.py).

The package groups its public code under `dishka.py`, `invalidation.py`, `layered.py`, `memory.py`, `redis.py`.

## Family dependencies

```mermaid
graph LR

    papilio-cache -. optional .-> papilio-redis
```
