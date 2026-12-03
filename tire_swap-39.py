# === Stage 39: Что требует внимания ===
# Project: TireSwap
from datetime import date


def days_until_expires(storage_date, storage_months=5):
    """Return how many days remain before a set is considered out of season."""
    today = date.today()
    due = storage_date.replace(year=storage_date.year + (1 if storage_date.month <= storage_months else 0),
                               month=storage_date.month + storage_months)
    return (due - today).days


def is_overdue(set_name, storage_date):
    return days_until_expires(storage_date) <= 0


def is_stuck(set_name, mileage):
    return mileage <= 0


def is_incomplete(record):
    return not record.get("name") or not record.get("size") or not record.get("season")


def attention_report(records):
    """Group records that need attention: overdue, stuck or incomplete."""
    overdue = []
    stuck = []
    incomplete = []
    for record in records:
        name = record.get("name")
        if is_incomplete(record):
            incomplete.append(name)
            continue
        if is_overdue(name, record.get("storage_date")):
            overdue.append(name)
        if is_stuck(name, record.get("mileage", 0)):
            stuck.append(name)
    return {"overdue": overdue, "stuck": stuck, "incomplete": incomplete}
