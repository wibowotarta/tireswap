# === Stage 78: Кэш отчётов ===
# Project: TireSwap
import time
from dataclasses import dataclass, field
from typing import Callable, Hashable, Optional


@dataclass
class CacheEntry:
    value: object
    key: Hashable
    expires_at: float
    last_access: float


class ReportCache:
    def __init__(self, ttl: float = 60.0) -> None:
        self.ttl = ttl
        self._store: dict[Hashable, CacheEntry] = {}

    def get(self, key: Hashable, loader: Callable[[], object]) -> object:
        entry = self._store.get(key)
        if entry is None or not self._is_valid(entry):
            entry = CacheEntry(value=loader(), key=key,
                               expires_at=time.time() + self.ttl,
                               last_access=time.time())
            self._store[key] = entry
            return entry.value
        entry.last_access = time.time()
        return entry.value

    def invalidate(self, key: Optional[Hashable] = None) -> None:
        if key is None:
            self._store.clear()
        else:
            self._store.pop(key, None)

    def _is_valid(self, entry: CacheEntry) -> bool:
        return entry.expires_at > time.time()


def build_report_cache(ttl: float = 60.0) -> ReportCache:
    return ReportCache(ttl=ttl)


def cache_report(cache: ReportCache, key: Hashable,
                 loader: Callable[[], object]) -> object:
    return cache.get(key, loader)


def clear_report_cache(cache: ReportCache) -> None:
    cache.invalidate()


def clear_report_cache_key(cache: ReportCache, key: Hashable) -> None:
    cache.invalidate(key)
