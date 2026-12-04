# === Stage 40: Рекомендации ===
# Project: TireSwap
from dataclasses import dataclass
from datetime import date


@dataclass
class TireKit:
    name: str
    size: str
    season: str
    mileage: float
    stored: bool = False


@dataclass
class Swap:
    date: date
    from_season: str
    to_season: str
    mileage: float


def recommend_next_action(kits: list[TireKit], swaps: list[Swap], today: date) -> str:
    if not kits:
        return "Add the first tire kit to get started."

    if not swaps:
        return "Schedule your first swap to build history."

    seasons = {kit.season for kit in kits}
    if len(seasons) < 2:
        return "Add a kit for the opposite season to enable rotation."

    winter_kit = next((k for k in kits if k.season.lower() == "winter"), None)
    summer_kit = next((k for k in kits if k.season.lower() == "summer"), None)

    last_swap = max(swaps, key=lambda s: s.date)
    last_to = last_swap.to_season

    if winter_kit and summer_kit and not winter_kit.stored:
        return f"Store your winter kit: {winter_kit.name} ({winter_kit.size})."

    if winter_kit and summer_kit and winter_kit.stored and last_to == "winter":
        return "Swap to summer tires now that winter is over."

    max_mileage = max(kit.mileage for kit in kits)
    slowest = max(kits, key=lambda k: k.mileage)
    threshold = max_mileage * 0.85

    if slowest.mileage >= threshold:
        return f"Rotate or replace {slowest.name} ({slowest.size}) at {slowest.mileage:.0f} km."

    return "Nothing urgent: keep tires stored and monitor mileage."
