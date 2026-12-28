from collections.abc import Callable, Mapping, Sequence
from inspect import BoundArguments, Parameter, signature
from typing import Generic, TypeVar

from ._key import (
    KeyValue,
    arguments,
    call_prefix,
    encode_key,
    explicit_key,
    receiver_offset,
)
from ._missing import MISSING, Missing

K = TypeVar("K")
T = TypeVar("T")


class Batch(Generic[K, T]):
    """Track hits and missing identifiers for one grouped read."""

    def __init__(self, keys: dict[K, str], values: Sequence[T | Missing], /) -> None:
        self._keys = keys
        self._values: dict[K, T] = {}
        self.missing: list[K] = []
        for item, value in zip(keys, values):
            if value is MISSING:
                self.missing.append(item)
            else:
                self._values[item] = value

    def fill(self, source: Mapping[K, T], /) -> dict[str, T]:
        writes: dict[str, T] = {}
        for item in self.missing:
            if item in source:
                value = source[item]
                self._values[item] = value
                writes[self._keys[item]] = value
        return writes

    def result(self) -> dict[K, T]:
        if not self.missing:
            return self._values
        return {item: self._values[item] for item in self._keys if item in self._values}


class BatchKeys:
    """Prepare a loader once and compute the common key suffix once per batch."""

    def __init__(
        self, load: Callable[..., object], key: Callable[..., KeyValue] | None
    ) -> None:
        self.signature = signature(load)
        members = self.signature.parameters.values()
        params = tuple(members)
        first = params[0].name if params else None
        self.offset = receiver_offset(load, first)
        positional = (Parameter.POSITIONAL_ONLY, Parameter.POSITIONAL_OR_KEYWORD)
        if len(params) <= self.offset or params[self.offset].kind not in positional:
            raise TypeError(
                "The batch loader needs a positional identifiers parameter."
            )
        self.selector = explicit_key(key, load) if key is not None else None
        self.prefix = call_prefix(load)
        self.arity = len(params) if all(p.kind in positional for p in params) else None
        self.variadic = params[-1].kind is Parameter.VAR_KEYWORD

    def encode(
        self,
        items: Mapping[K, None],
        args: tuple[object, ...],
        kwargs: Mapping[str, object],
        bound: BoundArguments | None,
    ) -> dict[K, str]:
        start = self.offset + 1
        if self.selector is not None:
            head, tail = args[: self.offset], args[start:]
            keys: dict[K, str] = {}
            for item in items:
                value = self.selector((*head, item, *tail), kwargs)
                keys[item] = "key:" + encode_key(value)
            return keys

        if not kwargs and len(args) == self.arity:
            suffix = args[start:]
        else:
            if bound is None:
                bound = self.signature.bind(*args, **kwargs)
                bound.apply_defaults()
            suffix = arguments(bound, start, self.variadic)
        return {item: self.prefix + encode_key((item, *suffix)) for item in items}
