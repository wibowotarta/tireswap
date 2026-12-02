# === Stage 38: Активность по дням недели ===
# Project: TireSwap
from collections import Counter


def activity_by_day(records):
    """Return a text map of activity counts by weekday.

    Accepts an iterable of records that expose either a ``weekday``
    attribute or a ``date`` attribute carrying a ``weekday`` attribute.
    Days are reported in a fixed, human-friendly order.
    """
    order = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    counts = Counter()
    for record in records:
        if hasattr(record, "date"):
            day = getattr(record.date, "weekday", None)
        else:
            day = getattr(record, "weekday", None)
        if day is None:
            continue
        try:
            index = day.weekday()
        except AttributeError:
            index = day
        if 0 <= index < len(order):
            counts[order[index]] += 1
    lines = [f"{label}: {counts[label]:>3}" for label in order]
    return "\n".join(lines)


def activity_by_month(records):
    """Return a text map of activity counts grouped by month.

    Records may expose a ``date`` attribute with a ``month`` attribute.
    """
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
              "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    counts = Counter()
    for record in records:
        if hasattr(record, "date"):
            month = getattr(record.date, "month", None)
        else:
            month = getattr(record, "month", None)
        if month is None:
            continue
        try:
            index = month - 1
        except AttributeError:
            index = month - 1
        if 0 <= index < len(months):
            counts[months[index]] += 1
    lines = [f"{label}: {counts[label]:>3}" for label in months]
    return "\n".join(lines)
