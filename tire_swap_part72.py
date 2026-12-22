# === Stage 72: Тесты запросов ===
# Project: TireSwap
def filter_by_season(kits, season):
    return [kit for kit in kits if kit["season"] == season]


def sort_by_mileage(kits, reverse=False):
    return sorted(kits, key=lambda kit: kit["mileage"], reverse=reverse)


def search_by_name(kits, query):
    query = query.lower()
    return [kit for kit in kits if query in kit["name"].lower()]


def sort_by_name(kits, reverse=False):
    return sorted(kits, key=lambda kit: kit["name"], reverse=reverse)


def search_by_size(kits, size):
    return [kit for kit in kits if kit["size"] == size]


def filter_by_season_and_search(kits, season, query):
    query = query.lower()
    return [kit for kit in kits if kit["season"] == season and query in kit["name"].lower()]


def sort_filtered(kits, key, reverse=False):
    return sorted(kits, key=lambda kit: kit[key], reverse=reverse)


def filter_and_search(kits, season=None, query=None, size=None):
    result = kits
    if season is not None:
        result = [kit for kit in result if kit["season"] == season]
    if size is not None:
        result = [kit for kit in result if kit["size"] == size]
    if query is not None:
        query = query.lower()
        result = [kit for kit in result if query in kit["name"].lower()]
    return result


def search_and_sort(kits, query, key, reverse=False):
    query = query.lower()
    matches = [kit for kit in kits if query in kit["name"].lower()]
    return sorted(matches, key=lambda kit: kit[key], reverse=reverse)


def sort_by_mileage_then_season(kits, reverse=False):
    return sorted(
        kits,
        key=lambda kit: (kit["mileage"], kit["season"]),
        reverse=reverse,
    )


def filter_by_season_and_sort(kits, season, key, reverse=False):
    filtered = [kit for kit in kits if kit["season"] == season]
    return sorted(filtered, key=lambda kit: kit[key], reverse=reverse)


def search_with_size_and_season(kits, query, size, season):
    query = query.lower()
    return [
        kit
        for kit in kits
        if kit["season"] == season and kit["size"] == size and query in kit["name"].lower()
    ]


def sort_by_name_then_mileage(kits, reverse=False):
    return sorted(
        kits,
        key=lambda kit: (kit["name"], kit["mileage"]),
        reverse=reverse,
    )
