# === Stage 43: Импорт из JSON ===
# Project: TireSwap
import json
import re


class ImportReport:
    """Tracks accepted and rejected records during an import."""

    def __init__(self):
        self.accepted = []
        self.rejected = []

    def add_accepted(self, record):
        self.accepted.append(record)

    def add_rejected(self, line_number, message, record):
        self.rejected.append({"line": line_number, "message": message, "record": record})

    def summary(self):
        return {
            "accepted": len(self.accepted),
            "rejected": len(self.rejected),
        }


def _is_valid_size(size):
    if not isinstance(size, str):
        return False
    pattern = r"^[0-9]+R[0-9]{2,3}$"
    return bool(re.fullmatch(pattern, size))


def _is_valid_season(season):
    return season in ("summer", "winter")


def _parse_record(values):
    size = values.get("size")
    if not _is_valid_size(size):
        return None, f"invalid size '{size}'"
    season = values.get("season")
    if not _is_valid_season(season):
        return None, f"invalid season '{season}'"
    try:
        mileage = int(values.get("mileage", 0))
    except (TypeError, ValueError):
        return None, f"invalid mileage '{values.get('mileage')}'"
    if mileage < 0:
        return None, "negative mileage"
    return {
        "name": values.get("name"),
        "size": size,
        "season": season,
        "mileage": mileage,
    }, None


def import_kits(json_string):
    report = ImportReport()
    try:
        data = json.loads(json_string)
    except json.JSONDecodeError as error:
        report.add_rejected(0, f"invalid json: {error}", json_string)
        return report, []

    if not isinstance(data, list):
        report.add_rejected(1, "expected a list of records", data)
        return report, []

    for line_number, item in enumerate(data, start=1):
        if not isinstance(item, dict):
            report.add_rejected(line_number, "record must be an object", item)
            continue
        record, error = _parse_record(item)
        if error is not None:
            report.add_rejected(line_number, error, item)
            continue
        report.add_accepted(record)

    return report, report.accepted
