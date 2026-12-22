# === Stage 71: Ближайшая неделя ===
# Project: TireSwap
from datetime import datetime, timedelta


def group_changes_by_week(changes, now=None):
    """Group swap records into a 7-day planner starting from ``now``.

    Returns a tuple ``(days, buckets)`` where ``days`` is a list of seven
    ``datetime`` objects (``now`` through ``now + 6 days``) and ``buckets``
    is a list of the same length. Each bucket holds the swaps scheduled for
    that day, ordered by their ``date``. Records without a valid ``date``
    are ignored.
    """
    if now is None:
        now = datetime.now()

    days = [now + timedelta(days=i) for i in range(7)]
    buckets = [[] for _ in days]

    for change in changes:
        try:
            change_date = datetime.fromisoformat(change["date"])
        except (KeyError, TypeError, ValueError):
            continue

        index = min((i for i, day in enumerate(days) if change_date <= day),
                    default=None)
        if index is None:
            continue
        buckets[index].append(change)

    for bucket in buckets:
        bucket.sort(key=lambda item: item.get("date"))

    return days, buckets


def format_week_planner(days, buckets):
    """Render the week planner as a compact multi-line string."""
    lines = []
    for day, bucket in zip(days, buckets):
        header = day.strftime("%a %Y-%m-%d")
        if bucket:
            items = ", ".join(
                f'{c.get("kit", "?")} {c.get("odometer", "?")} km'
                for c in bucket
            )
            lines.append(f"{header}: {items}")
        else:
            lines.append(f"{header}: —")
    return "\n".join(lines)
