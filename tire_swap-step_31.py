# === Stage 31: Топ записей ===
# Project: TireSwap
from collections import Counter


def top_n_kits(kits, field, n):
    """Return the n kits with the highest values of the given field.

    Args:
        kits: iterable of kit records (dicts or objects).
        field: attribute or dict key to rank by.
        n: number of top kits to return.

    Returns:
        A list of the top n kits, ordered from highest to lowest field value.
        When n is None or omitted, the full ranking is returned.
    """
    if n is None:
        return sorted(kits, key=_extract(field), reverse=True)

    counter = Counter(_extract(field)(k) for k in kits)
    return [kit for value, kit in counter.most_common(n)]


def top_n_kits_desc(kits, field, n):
    """Return the n kits with the lowest values of the given field.

    This is the counterpart of top_n_kits for, e.g., the least-used kits that
    should be swapped out for the upcoming season.
    """
    if n is None:
        return sorted(kits, key=_extract(field))

    counter = Counter(_extract(field)(k) for k in kits)
    return [kit for value, kit in counter.most_common(-n)]


def _extract(field):
    """Build a key function from an attribute name or dict key."""
    if callable(field):
        return field

    def getter(record):
        if isinstance(record, dict):
            return record[field]
        return getattr(record, field)

    return getter
