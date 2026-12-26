# === Stage 80: Генератор демо-данных ===
# Project: TireSwap
import random

SEASON_LABELS = ["winter", "summer", "all-season"]
TIRE_SIZES = ["185/65R15", "195/65R15", "205/55R16", "215/45R17", "225/40R18"]
WINTER_SIZES = ["195/65R15", "205/55R16", "225/45R17"]
SUMMER_SIZES = ["185/65R15", "195/65R15", "205/55R16", "215/45R17", "225/40R18"]
ALL_SEASON_SIZES = ["195/65R15", "205/55R16", "215/45R17"]
KIT_NAMES = ["House Kit", "Weekend Kit", "Road Ready", "Deep Snow", "Touring", "Daily Driver"]


def generate_demo_set(seed=42, kits=30, miles_range=(0, 80000)):
    rng = random.Random(seed)
    kits_data = []
    for idx in range(kits):
        season = rng.choice(SEASON_LABELS)
        size_pool = WINTER_SIZES if season == "winter" else SUMMER_SIZES if season == "summer" else ALL_SEASON_SIZES
        size = rng.choice(size_pool)
        name = rng.choice(KIT_NAMES)
        miles = rng.randint(*miles_range)
        kits_data.append({
            "id": f"KIT-{idx + 1:04d}",
            "name": name,
            "size": size,
            "season": season,
            "miles": miles,
        })
    return kits_data


if __name__ == "__main__":
    data = generate_demo_set()
    for kit in data[:10]:
        print(f"{kit['id']} | {kit['name']} | {kit['size']} | {kit['season']} | {kit['miles']} miles")
    print(f"Total kits generated: {len(data)}")
