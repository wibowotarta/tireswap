# === Stage 44: Экспорт в CSV ===
# Project: TireSwap
import csv
import io


def export_set_to_csv_string(set_name, size, season, mileage):
    buffer = io.StringIO()
    writer = csv.writer(buffer)
    writer.writerow(["name", "size", "season", "mileage"])
    writer.writerow([set_name, size, season, mileage])
    return buffer.getvalue()


def export_changes_to_csv_string(changes, set_name):
    buffer = io.StringIO()
    writer = csv.writer(buffer)
    writer.writerow(["change_id", "date", "before", "after", "set_name"])
    for change in changes:
        writer.writerow(
            [
                change["id"],
                change["date"],
                change["before"],
                change["after"],
                change["set_name"],
            ]
        )
    return buffer.getvalue()


def export_sets_and_changes(set_name, changes):
    buffer = io.StringIO()
    writer = csv.writer(buffer)
    writer.writerow(["set_name", "change_id", "date", "before", "after"])
    for change in changes:
        writer.writerow(
            [
                set_name,
                change["id"],
                change["date"],
                change["before"],
                change["after"],
            ]
        )
    return buffer.getvalue()
