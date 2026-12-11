# === Stage 51: Табличный вывод ===
# Project: TireSwap
import textwrap


def _truncate(value, width):
    """Truncate a string to fit the given column width, keeping a trailing ellipsis."""
    text = str(value)
    if len(text) <= width:
        return text
    return text[: max(0, width - 3)] + "..."


def render_swap_table(swaps, columns=None):
    """Render a list of swap records as an aligned, wrapped console table.

    Args:
        swaps: iterable of dicts, each mapping a column name to its value.
        columns: optional list of column names to display in order.
                 Defaults to the union of keys found in the records.

    Returns:
        A single string containing the formatted table.
    """
    if not swaps:
        return "No swaps recorded yet."

    if columns is None:
        columns = sorted({key for record in swaps for key in record})

    rows = [[_truncate(record.get(col, ""), 24) for col in columns] for record in swaps]

    widths = [len(col) for col in columns]
    for row in rows:
        for index, cell in enumerate(row):
            widths[index] = max(widths[index], len(cell))

    header = " | ".join(col.ljust(widths[col]) for col in columns)
    separator = "-+-".join("-" * width for width in widths)

    lines = [header, separator]
    for row in rows:
        lines.append(" | ".join(cell.ljust(widths[col]) for col, cell in enumerate(row)))

    wrapped_lines = [textwrap.fill(line, width=78) for line in lines]
    return "\n".join(wrapped_lines)
