# === Stage 75: Проверки на случайных данных ===
# Project: TireSwap
import random

SEED = 12345
SAMPLE_SIZE = 200

def generate_random_sets(count, seed):
    random.seed(seed)
    seasons = ["summer", "winter"]
    sizes = ["195/65 R15", "205/55 R16", "225/45 R17"]
    names = ["Standard", "Eco", "Comfort", "Sport", "AllSeason"]
    sets = []
    for _ in range(count):
        name = random.choice(names)
        size = random.choice(sizes)
        season = random.choice(seasons)
        mileage = random.randint(0, 100000)
        sets.append({"name": name, "size": size, "season": season, "mileage": mileage})
    return sets

def validate_set(set_data):
    errors = []
    if not set_data.get("name"):
        errors.append("name is missing")
    if not set_data.get("size"):
        errors.append("size is missing")
    if set_data.get("season") not in ("summer", "winter", "allseason"):
        errors.append("invalid season")
    if not isinstance(set_data.get("mileage"), int) or set_data["mileage"] < 0:
        errors.append("invalid mileage")
    return errors

def validate_season_compatibility(set_data, change_data):
    errors = []
    set_season = set_data.get("season", "").lower()
    change_season = change_data.get("season", "").lower()
    if set_season != "allseason":
        if set_season != change_season:
            errors.append("set season does not match change season")
    return errors

def main():
    sets = generate_random_sets(SAMPLE_SIZE, SEED)
    total_errors = 0
    for set_data in sets:
        errors = validate_set(set_data)
        total_errors += len(errors)
    print(f"Generated {len(sets)} sets, found {total_errors} validation errors")

if __name__ == "__main__":
    main()
