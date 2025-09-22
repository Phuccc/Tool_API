"""Shared utility helpers for the project."""
from __future__ import annotations

from typing import Iterable, TypeVar

T = TypeVar("T")


def chunk(iterable: Iterable[T], size: int) -> Iterable[list[T]]:
    """Yield successive chunks from *iterable* of length *size*."""
    bucket: list[T] = []
    for item in iterable:
        bucket.append(item)
        if len(bucket) == size:
            yield bucket
            bucket = []
    if bucket:
        yield bucket
