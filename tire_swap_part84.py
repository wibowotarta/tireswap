# === Stage 84: Вспомогательные функции ===
# Project: TireSwap
def format_set(summary):
    return f"{summary['name']} {summary['size']} {summary['season']}"


def format_change(record):
    return (
        f"{record['date']} {record['from_set']} -> {record['to_set']} "
        f"{record['odometer']}"
    )


def find_set_by_name(kit_registry, name):
    for kit in kit_registry:
        if kit["name"] == name:
            return kit
    return None


def find_set_by_size_and_season(kit_registry, size, season):
    for kit in kit_registry:
        if kit["size"] == size and kit["season"] == season:
            return kit
    return None


def set_kit_miles(kit_registry, name, new_miles):
    kit = find_set_by_name(kit_registry, name)
    if kit is None:
        raise KeyError(f"kit '{name}' not found")
    kit["miles"] = new_miles
    return kit


def add_change(change_log, record):
    copy = dict(record)
    copy.setdefault("id", len(change_log) + 1)
    change_log.append(copy)
    return change_log


def sort_changes_by_date(change_log):
    return sorted(change_log, key=lambda record: record["date"])


def count_changes_for_set(change_log, set_name):
    return sum(1 for record in change_log if record["to_set"] == set_name)


def latest_miles_for_set(kit_registry, name):
    kit = find_set_by_name(kit_registry, name)
    return kit["miles"] if kit else None


def summary_report(kit_registry, change_log):
    lines = []
    for kit in sorted(kit_registry, key=lambda k: k["name"]):
        lines.append(format_set(kit))
        lines.append(f"  {latest_miles_for_set(kit_registry, kit['name'])} miles")
        lines.append(f"  {count_changes_for_set(change_log, kit['name'])} swaps")
    return "\n".join(lines)
