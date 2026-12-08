# === Stage 48: Восстановление из копии ===
# Project: TireSwap
def restore_backup(path, validate=True):
    """Load a TireSwap backup file and (optionally) validate its structure."""
    try:
        with open(path, "r", encoding="utf-8") as handle:
            data = json.load(handle)
    except FileNotFoundError:
        raise ValueError(f"Backup file not found: {path}")
    except json.JSONDecodeError as error:
        raise ValueError(f"Backup file is not valid JSON: {error}")

    if not isinstance(data, dict):
        raise ValueError("Backup must be a JSON object at the top level")

    if validate:
        _validate_structure(data)

    return data


def _validate_structure(data):
    """Check that the backup contains the expected entities and fields."""
    required = {"kits": list, "swaps": list}
    for entity, expected in required.items():
        if entity not in data:
            raise ValueError(f"Missing entity '{entity}' in backup")
        if not isinstance(data[entity], expected):
            raise ValueError(f"Entity '{entity}' must be a list")

    _check_kit_fields(data["kits"])
    _check_swap_fields(data["swaps"])


def _check_kit_fields(kits):
    for index, kit in enumerate(kits):
        if not isinstance(kit, dict):
            raise ValueError(f"Kit #{index} must be an object")
        for field in ("name", "size", "season", "mileage"):
            if field not in kit:
                raise ValueError(f"Kit #{index} is missing field '{field}'")


def _check_swap_fields(swaps):
    for index, swap in enumerate(swaps):
        if not isinstance(swap, dict):
            raise ValueError(f"Swap #{index} must be an object")
        for field in ("kit_name", "from_season", "to_season", "date"):
            if field not in swap:
                raise ValueError(f"Swap #{index} is missing field '{field}'")


def save_backup(path, data):
    """Write the current TireSwap data to a backup file."""
    with open(path, "w", encoding="utf-8") as handle:
        json.dump(data, handle, indent=2, ensure_ascii=False)
    return path
