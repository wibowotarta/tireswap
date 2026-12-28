# === Stage 85: Демонстрационный сценарий ===
# Project: TireSwap
from collections import namedtuple


TireKit = namedtuple("TireKit", ["name", "size", "season", "mileage"])


def demo():
    summer = TireKit("Michelin Primacy", "205/55 R16", "summer", 12500)
    winter = TireKit("Nokian Hakkapeliitta", "205/55 R16", "winter", 0)

    print("=== TireSwap demo ===")
    print("Summer kit:", summer.name, summer.size, summer.season, "km", summer.mileage)
    print("Winter kit:", winter.name, winter.size, winter.season, "km", winter.mileage)

    changes = []

    def record_change(kit, date):
        changes.append((kit, date))
        print("Recorded change:", kit.name, "on", date)

    record_change(summer, "2024-04-10")
    record_change(winter, "2024-10-18")

    print("Total changes:", len(changes))
    for kit, date in changes:
        print("  ", date, "->", kit.name)


if __name__ == "__main__":
    demo()
