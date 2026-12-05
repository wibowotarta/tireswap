# === Stage 41: Сериализация ===
# Project: TireSwap
import json

SERIALIZATION_VERSION = 1


def serialize_set(set_data):
    """Serialize a tire set to a version-checked dict."""
    return {
        "version": SERIALIZATION_VERSION,
        "name": set_data["name"],
        "size": set_data["size"],
        "season": set_data["season"],
        "mileage_km": set_data["mileage_km"],
    }


def serialize_swap(swap_data):
    """Serialize a swap record to a version-checked dict."""
    return {
        "version": SERIALIZATION_VERSION,
        "set_name": swap_data["set_name"],
        "date": swap_data["date"],
        "from_season": swap_data["from_season"],
        "to_season": swap_data["to_season"],
        "mileage_km": swap_data["mileage_km"],
    }


def deserialize_set(payload):
    """Deserialize a tire set from a version-checked dict."""
    _check_version(payload)
    return {
        "name": payload["name"],
        "size": payload["size"],
        "season": payload["season"],
        "mileage_km": payload["mileage_km"],
    }


def deserialize_swap(payload):
    """Deserialize a swap record from a version-checked dict."""
    _check_version(payload)
    return {
        "set_name": payload["set_name"],
        "date": payload["date"],
        "from_season": payload["from_season"],
        "to_season": payload["to_season"],
        "mileage_km": payload["mileage_km"],
    }


def _check_version(payload):
    """Raise an error if the payload format version is unsupported."""
    if not isinstance(payload, dict):
        raise ValueError("Serialization payload must be a dictionary")
    version = payload.get("version")
    if version != SERIALIZATION_VERSION:
        raise ValueError(
            f"Unsupported serialization format version: {version} "
            f"(expected {SERIALIZATION_VERSION})"
        )
