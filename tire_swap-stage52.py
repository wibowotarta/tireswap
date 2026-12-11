# === Stage 52: Карточка записи ===
# Project: TireSwap
from dataclasses import dataclass, field
from datetime import date


@dataclass
class TireSwapRecord:
    """One compact card: a tire-set with nested swaps."""

    set_id: str
    title: str
    size: str
    season: str
    mileage: int
    storage: str
    swaps: list[TireSwapRecord] = field(default_factory=list)

    @property
    def swap_count(self) -> int:
        return len(self.swaps)

    def find_swap(self, swap_id: str) -> TireSwapRecord | None:
        for swap in self.swaps:
            if swap.swap_id == swap_id:
                return swap
        return None

    def add_swap(self, swap: TireSwapRecord) -> None:
        self.swaps.append(swap)

    def render_card(self) -> str:
        lines = [f"▸ {self.title} ({self.size}, {self.season})",
                 f"  mileage: {self.mileage} km | storage: {self.storage}",
                 f"  swaps: {self.swap_count}"]
        for swap in self.swaps:
            lines.append(swap.render_card())
        return "\n".join(lines)


@dataclass
class TireSwapRecord:
    """A single swap nested inside a set card."""

    swap_id: str
    date: date
    from_storage: str
    to_storage: str

    def render_card(self) -> str:
        return (f"  └ #{self.swap_id} {self.date.isoformat()}\n"
                f"      {self.from_storage} → {to_storage}")
