# === Stage 86: Самопроверка ===
# Project: TireSwap
def print_report(sets, swaps):
    print("=== TireSwap readiness report ===")
    total_sets = len(sets)
    total_swaps = len(swaps)
    total_miles = sum(set["mileage"] for set in sets)
    print(f"Total sets: {total_sets}")
    print(f"Total swaps: {total_swaps}")
    print(f"Total miles: {total_miles}")

    seasons = {}
    for set in sets:
        seasons.setdefault(set["season"], 0)
        seasons[set["season"]] += 1
    print("Seasons:", seasons)

    self_checks = []
    for set in sets:
        if set["season"] not in ("summer", "winter"):
            self_checks.append(f"bad season in {set['name']}")
        if set["size"] not in ("195/65 R15", "205/55 R16", "225/45 R17"):
            self_checks.append(f"bad size in {set['name']}")
        if set["mileage"] < 0:
            self_checks.append(f"negative mileage in {set['name']}")

    if self_checks:
        print("Issues found:", self_checks)
    else:
        print("Self-check passed.")

    return self_checks


def check_ready(sets, swaps):
    problems = print_report(sets, swaps)
    return len(problems) == 0
