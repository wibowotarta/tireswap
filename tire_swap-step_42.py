# === Stage 42: Экспорт в JSON ===
# Project: TireSwap
"""TireSwap - export season kit data to a JSON string."""

import json


def to_dict(kit):
    """Convert a season kit record into a plain dictionary.

    Accepts either a mapping or a simple namespace-like object and returns
    an ordered dict using the documented field names.
    """
    if isinstance(kit, dict):
        data = dict(kit)
    else:
        data = {
            "name": getattr(kit, "name"),
            "size": getattr(kit, "size"),
            "season": getattr(kit, "season"),
            "mileage": getattr(kit, "mileage"),
        }
    return data


def export_kits(kits):
    """Serialize a collection of kits to an indented JSON string.

    Keys are sorted for stable output and the document is indented by two
    spaces for readability.
    """
    payload = [to_dict(kit) for kit in kits]
    return json.dumps(payload, indent=2, sort_keys=True, ensure_ascii=False)


def export_changes(changes):
    """Serialize a collection of swap records to an indented JSON string."""
    payload = [to_dict(change) for change in changes]
    return json.dumps(payload, indent=2, sort_keys=True, ensure_ascii=False)


if __name__ == "__main__":
    sample = [
        {
            "name": "Summer Set",
            "size": "205/55 R16",
            "season": "summer",
            "mileage": 42000,
        },
        {
            "name": "Winter Set",
            "size": "205/55 R16",
            "season": "winter",
            "mileage": 38500,
        },
    ]
    print(export_kits(sample))
