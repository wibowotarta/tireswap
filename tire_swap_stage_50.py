# === Stage 50: Отчёт в Markdown ===
# Project: TireSwap
from datetime import datetime


def render_markdown_report(sets, swaps, last_change_date=None):
    """Build a Markdown report string from tire-set and swap records."""
    lines = ["# TireSwap Seasonal Tire Report", ""]
    lines.append(f"Generated on: {datetime.now():%Y-%m-%d}")
    lines.append("")
    lines.append("## Tire Sets")
    lines.append("")
    lines.append("| Name | Size | Season | Mileage (km) |")
    lines.append("| --- | --- | --- | --- |")
    for set_name, size, season, mileage in sets:
        lines.append(f"| {set_name} | {size} | {season} | {mileage} |")
    lines.append("")
    lines.append("## Change Records")
    lines.append("")
    lines.append("| Date | From Set | To Set | Mileage (km) |")
    lines.append("| --- | --- | --- | --- |")
    for change_date, from_set, to_set, mileage in swaps:
        if from_set is None:
            from_display = "-"
        else:
            from_display = from_set
        if to_set is None:
            to_display = "-"
        else:
            to_display = to_set
        lines.append(f"| {change_date} | {from_display} | {to_display} | {mileage} |")
    lines.append("")
    return "\n".join(lines)


def format_change_date(date_str):
    """Return a date string formatted as YYYY-MM-DD."""
    try:
        parsed = datetime.strptime(date_str, "%Y-%m-%d")
        return parsed.strftime("%Y-%m-%d")
    except ValueError:
        try:
            parsed = datetime.strptime(date_str, "%d/%m/%Y")
            return parsed.strftime("%Y-%m-%d")
        except ValueError:
            return date_str


def escape_markdown(text):
    """Escape characters that Markdown treats as table separators."""
    for char in ("|", "\\"):
        text = text.replace(char, "\\" + char)
    return text


def write_report_to_file(report_text, filename):
    """Write the report text to a Markdown file."""
    with open(filename, "w", encoding="utf-8") as file:
        file.write(report_text)
    return filename
