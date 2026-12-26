# === Stage 79: Индексы по полям ===
# Project: TireSwap
from collections import defaultdict


class TireIndex:
    """In-memory inverted index for quick lookups by tire name and size."""

    def __init__(self):
        self._by_name = defaultdict(list)
        self._by_size = defaultdict(list)

    def add(self, kit):
        self._by_name[kit.name].append(kit)
        self._by_size[kit.size].append(kit)

    def remove(self, kit):
        self._by_name[kit.name] = [
            existing for existing in self._by_name[kit.name] if existing is not kit
        ]
        self._by_size[kit.size] = [
            existing for existing in self._by_size[kit.size] if existing is not kit
        ]
        if not self._by_name[kit.name]:
            del self._by_name[kit.name]
        if not self._by_size[kit.size]:
            del self._by_size[kit.size]

    def find_by_name(self, name):
        return list(self._by_name.get(name, ()))

    def find_by_size(self, size):
        return list(self._by_size.get(size, ()))
