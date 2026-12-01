# === Stage 34: Сравнение периодов ===
# Project: TireSwap
from __future__ import annotations


def compare_periods(set_a: dict, set_b: dict) -> dict:
    """Compare two tire-season periods by their key metrics.

    Each period is a mapping with keys: name, size, season, mileage.
    The function returns a report describing how the two periods relate
    to each other across every shared metric.
    """
    report = {}
    for key in set_a:
        value_a = set_a.get(key)
        value_b = set_b.get(key)
        if value_a == value_b:
            report[key] = "same"
        elif value_a is None or value_b is None:
            report[key] = "unknown"
        elif value_a > value_b:
            report[key] = "higher_in_a"
        elif value_a < value_b:
            report[key] = "higher_in_b"
        else:
            report[key] = "same"
    return report


def dominant_period(set_a: dict, set_b: dict) -> str:
    """Return the name of the period that leads on the highest metric.

    The mileage metric is treated as the deciding factor because it is
    the only numeric indicator of how much driving happened. If the
    mileage cannot be compared, the period with the later season is
    considered dominant, since the next season usually follows.
    """
    mileage_a = set_a.get("mileage")
    mileage_b = set_b.get("mileage")
    if mileage_a is not None and mileage_b is not None:
        if mileage_a > mileage_b:
            return set_a.get("name", "period_a")
        if mileage_a < mileage_b:
            return set_b.get("name", "period_b")
    season_a = set_a.get("season", "")
    season_b = set_b.get("season", "")
    if season_a > season_b:
        return set_a.get("name", "period_a")
    if season_a < season_b:
        return set_b.get("name", "period_b")
    return "tie"
