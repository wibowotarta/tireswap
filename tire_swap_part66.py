# === Stage 66: Пошаговый ввод ===
# Project: TireSwap
from datetime import date


def prompt_set_name():
    while True:
        name = input("Enter set name: ").strip()
        if name:
            return name
        print("Set name must not be empty.")


def prompt_size():
    while True:
        raw = input("Enter size (e.g. 205/55 R16): ").strip()
        if raw:
            return raw
        print("Size must not be empty.")


def prompt_season():
    while True:
        raw = input("Enter season (winter/summer/all-season): ").strip().lower()
        if raw in ("winter", "summer", "all-season"):
            return raw
        print("Season must be one of: winter, summer, all-season.")


def prompt_mileage():
    while True:
        raw = input("Enter mileage in km: ").strip()
        if raw.isdigit():
            return int(raw)
        print("Mileage must be a non-negative integer number of km.")


def prompt_storage_date():
    while True:
        raw = input("Enter storage date (YYYY-MM-DD): ").strip()
        try:
            return date.fromisoformat(raw)
        except ValueError:
            print("Storage date must be a valid ISO date like 2024-01-15.")


def prompt_service_records():
    raw = input("Enter service records (comma separated): ").strip()
    records = []
    for part in raw.split(","):
        entry = part.strip()
        if entry:
            records.append(entry)
    return records


def build_new_set():
    print("Create a new set record")
    name = prompt_set_name()
    size = prompt_size()
    season = prompt_season()
    mileage = prompt_mileage()
    storage = prompt_storage_date()
    records = prompt_service_records()
    return {
        "name": name,
        "size": size,
        "season": season,
        "mileage": mileage,
        "storage_date": storage,
        "service_records": records,
    }
