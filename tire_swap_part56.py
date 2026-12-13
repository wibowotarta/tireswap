# === Stage 56: Напоминание о смене ===
# Project: TireSwap
from datetime import date, timedelta


def average_daily_temp_for_date(temperature_by_day: dict[date, float]) -> float | None:
    """Return the mean temperature recorded for a given date.

    The temperature data maps each calendar day to the average
    temperature (in degrees Celsius) measured that day.  When the
    requested date is not present in the data the function returns
    ``None`` so the caller can decide how to react.
    """
    if date in temperature_by_day:
        return temperature_by_day[date]
    return None


def average_daily_temp_range(
    temperature_by_day: dict[date, float],
    start: date,
    end: date,
) -> list[float]:
    """Collect the daily temperatures for every day from ``start`` to ``end``.

    The range is inclusive on both ends.  Days missing from the data
    contribute ``None`` to the result so the number of entries always
    matches the number of calendar days covered.
    """
    values: list[float] = []
    current = start
    while current <= end:
        values.append(temperature_by_day.get(current))
        current += timedelta(days=1)
    return values


def is_cold_season(average_temp: float | None, threshold: float = 7.0) -> bool:
    """Decide whether an average temperature marks the cold season.

    A day belongs to the cold season when its average temperature is
    at or below ``threshold``.  ``None`` temperatures are treated as
    unknown and therefore do not qualify as cold.
    """
    return average_temp is not None and average_temp <= threshold


def is_warm_season(average_temp: float | None, threshold: float = 18.0) -> bool:
    """Decide whether an average temperature marks the warm season.

    A day belongs to the warm season when its average temperature is
    strictly above ``threshold``.  ``None`` temperatures are unknown
    and therefore do not qualify as warm.
    """
    return average_temp is not None and average_temp > threshold


def find_season_change_date(
    temperature_by_day: dict[date, float],
    winter_kit: str,
    summer_kit: str,
    cold_threshold: float = 7.0,
    warm_threshold: float = 18.0,
) -> tuple[str, date]:
    """Return the kit to install and the date to do it on.

    Scan the weather record day by day from the first available day.
    The moment the average temperature first crosses the cold threshold
    the winter kit is recommended; the moment it first rises above the
    warm threshold the summer kit is recommended.  The very first day
    that satisfies either rule is chosen.
    """
    days = sorted(temperature_by_day.keys())
    for day in days:
        average = temperature_by_day[day]
        if average is None:
            continue
        if is_cold_season(average, cold_threshold):
            return winter_kit, day
        if is_warm_season(average, warm_threshold):
            return summer_kit, day
    raise ValueError("No season change date found in the weather data")


def recommend_change(
    temperature_by_day: dict[date, float],
    winter_kit: str,
    summer_kit: str,
) -> dict:
    """Build a friendly recommendation message for a kit set.

    The returned mapping contains the kit to install, the date to
    install it on and a human readable sentence describing the plan.
    """
    kit, day = find_season_change_date(temperature_by_day, winter_kit, summer_kit)
    message = f"Swap to {kit} on {day} because the weather turned for the season"
    return {"kit": kit, "date": day, "message": message}


if __name__ == "__main__":
    sample: dict[date, float] = {
        date(2024, 10, 1): 12.0,
        date(2024, 10, 2): 9.0,
        date(2024, 10, 3): 6.0,
        date(2024, 10, 4): 4.0,
        date(2024, 10, 5): 2.0,
        date(2024, 10, 6): 1.0,
    }
    plan = recommend_change(sample, "Winter Set 195/65 R15", "Summer Set 195/65 R15")
    print(plan)
