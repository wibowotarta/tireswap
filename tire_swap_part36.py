# === Stage 36: Ключевые метрики ===
# Project: TireSwap
from datetime import date


class TireKit:
    def __init__(self, name, size, season, mileage):
        self.name = name
        self.size = size
        self.season = season
        self.mileage = mileage


class Replacement:
    def __init__(self, kit, old_mileage, new_mileage, service_date):
        self.kit = kit
        self.old_mileage = old_mileage
        self.new_mileage = new_mileage
        self.service_date = service_date


def total_distance(replacements):
    return sum(r.new_mileage - r.old_mileage for r in replacements)


def average_kilometers_per_service(replacements):
    if not replacements:
        return 0.0
    total = total_distance(replacements)
    return round(total / len(replacements), 2)


def max_mileage_achieved(replacements):
    return max((r.new_mileage for r in replacements), default=0)


def total_services(replacements):
    return len(replacements)


def project_metrics(replacements):
    return {
        "total_services": total_services(replacements),
        "total_distance_km": total_distance(replacements),
        "average_km_per_service": average_kilometers_per_service(replacements),
        "max_mileage_km": max_mileage_achieved(replacements),
    }


def print_metrics(metrics):
    print("TireSwap Project Metrics")
    print("------------------------")
    print(f"Total services:            {metrics['total_services']}")
    print(f"Total distance covered:    {metrics['total_distance_km']} km")
    print(f"Avg km per service:        {metrics['average_km_per_service']} km")
    print(f"Max mileage achieved:      {metrics['max_mileage_km']} km")


def build_sample_data():
    kit_summer = TireKit("Michelin Primacy", "205/55 R16", "summer", 12000)
    kit_winter = TireKit("Hankook Winter i*cept", "205/55 R16", "winter", 0)

    r1 = Replacement(kit_summer, 0, 15000, date(2024, 3, 15))
    r2 = Replacement(kit_winter, 0, 8500, date(2024, 11, 2))
    r3 = Replacement(kit_summer, 15000, 22000, date(2025, 4, 10))
    return [r1, r2, r3]


if __name__ == "__main__":
    sample = build_sample_data()
    metrics = project_metrics(sample)
    print_metrics(metrics)
