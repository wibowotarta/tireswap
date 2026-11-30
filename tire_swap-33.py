# === Stage 33: Прогноз сроков ===
# Project: TireSwap
from dataclasses import dataclass, field
from datetime import date
from statistics import median


@dataclass
class Interval:
    """A single service-interval record."""
    start: date
    end: date

    def length_days(self) -> int:
        return (self.end - self.start).days


@dataclass
class KitForecast:
    """Forecast for a tire kit based on previous intervals."""
    kit_name: str
    intervals: list[Interval]
    next_service: date | None
    recommended_interval_days: int | None
    notes: str = ""


@dataclass
class SeasonalKit:
    """A tire kit with metadata and interval history."""
    name: str
    size: str
    season: str
    mileage: int
    intervals: list[Interval] = field(default_factory=list)


def _parse_interval(raw: str) -> Interval | None:
    """Parse a compact interval string like '2024-01-15|2024-07-20'."""
    if "|" not in raw:
        return None
    start_str, end_str = raw.split("|", 1)
    try:
        start = date.fromisoformat(start_str.strip())
        end = date.fromisoformat(end_str.strip())
    except ValueError:
        return None
    if end < start:
        return None
    return Interval(start=start, end=end)


def forecast_kit(kit: SeasonalKit) -> KitForecast:
    """Produce a forecast for the nearest upcoming service dates.

    Uses the median of the recorded intervals as the primary cadence,
    falling back to the most recent observed interval when fewer than
    two records are available.
    """
    valid = [iv for iv in kit.intervals if isinstance(iv, Interval)]
    valid.sort(key=lambda iv: iv.start)

    if not valid:
        return KitForecast(
            kit_name=kit.name,
            intervals=valid,
            next_service=None,
            recommended_interval_days=None,
            notes="No interval history available; schedule first service manually.",
        )

    lengths = [iv.length_days() for iv in valid]
    if len(lengths) >= 2:
        recommended = int(median(lengths))
    else:
        most_recent = valid[-1]
        recommended = most_recent.length_days()

    last = valid[-1]
    next_service = last.end + __import__("datetime").timedelta(days=recommended)

    notes = (
        f"Based on {len(lengths)} interval(s); "
        f"median cadence is {recommended} days."
    )
    if len(lengths) < 2:
        notes += " Using the single observed interval as a provisional estimate."

    return KitForecast(
        kit_name=kit.name,
        intervals=valid,
        next_service=next_service,
        recommended_interval_days=recommended,
        notes=notes,
    )
