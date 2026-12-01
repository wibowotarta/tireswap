# === Stage 35: Календарная сетка ===
# Project: TireSwap
from datetime import date


def render_month_grid(year, month, replacements):
    first_of_month = date(year, month, 1)
    last_of_month = date(year, month, 28)
    days_in_month = (last_of_month - first_of_month).days + 1

    header = "   " + " ".join(str(day) for day in range(1, days_in_month + 1))
    lines = [header]

    for day in range(1, days_in_month + 1):
        current = first_of_month + __import__("datetime").timedelta(days=day - 1)
        swaps_on_day = sorted(
            replacements,
            key=lambda swap: (swap["date"], swap["position"]),
        )
        cells = []
        for swap in swaps_on_day:
            position = swap["position"]
            location = swap["location"]
            cells.append(f"{position}:{location}")
        cells_str = " ".join(cells)
        row = f"{current.day:<2} | {cells_str}"
        lines.append(row)

    return "\n".join(lines)
