# === Stage 45: Импорт из CSV ===
# Project: TireSwap
import csv
import io
from dataclasses import dataclass
from typing import List, Optional, Dict


@dataclass
class TireKit:
    name: str
    size: str
    season: str
    mileage: float


def _clean(value: str) -> str:
    return (value or "").strip()


def import_tire_kits_from_csv(csv_text: str) -> List[TireKit]:
    reader = csv.DictReader(io.StringIO(csv_text))
    headers = {row: row.strip() for row in reader.fieldnames or []}
    required = ("name", "size", "season", "mileage")
    for header in required:
        if header not in headers:
            raise ValueError(f"Missing required column: {header}")
    mileage_header = headers["mileage"]
    kits: List[TireKit] = []
    for line_num, raw_row in enumerate(reader, start=2):
        row = {col: _clean(raw_row.get(headers[col], "")) for col in required}
        if not row["name"] or not row["size"] or not row["season"]:
            continue
        try:
            row["mileage"] = float(row["mileage"])
        except ValueError:
            row["mileage"] = 0.0
        kits.append(
            TireKit(
                name=row["name"],
                size=row["size"],
                season=row["season"],
                mileage=row["mileage"],
            )
        )
    return kits


def import_tire_kits_from_csv_file(path: str) -> List[TireKit]:
    with open(path, "r", encoding="utf-8", newline="") as handle:
        return import_tire_kits_from_csv(handle.read())


if __name__ == "__main__":
    sample = (
        "name,size,season,mileage\n"
        "Winter Set,205/55 R16,Winter,12500\n"
        "Summer Set,205/55 R16,Summer,8200\n"
        "Summer Set,225/45 R17,Summer,\n"
        "   \n"
        "Spare,185/65 R14,All Season,0\n"
    )
    loaded = import_tire_kits_from_csv(sample)
    for kit in loaded:
        print(f"{kit.name!r}, {kit.size}, {kit.season}, {kit.mileage}")
