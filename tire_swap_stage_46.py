# === Stage 46: Загрузка из файла ===
# Project: TireSwap
import json
import os
from typing import Optional


def load_state(path: str, default: dict) -> dict:
    """Load saved project state from a JSON file.

    Returns the parsed state, or ``default`` when the file is missing or
    corrupted. Never raises on file or parsing problems.
    """
    if not os.path.exists(path):
        return dict(default)
    try:
        with open(path, "r", encoding="utf-8") as handle:
            data = json.load(handle)
        if not isinstance(data, dict):
            raise ValueError("state is not a JSON object")
        return data
    except (OSError, ValueError, json.JSONDecodeError):
        return dict(default)


def save_state(path: str, state: dict) -> bool:
    """Persist project state to a JSON file.

    Returns ``True`` on success, ``False`` when writing fails.
    """
    try:
        with open(path, "w", encoding="utf-8") as handle:
            json.dump(state, handle, indent=2, ensure_ascii=False)
        return True
    except OSError:
        return False
