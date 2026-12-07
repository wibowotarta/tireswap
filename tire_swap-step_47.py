# === Stage 47: Ротация резервных копий ===
# Project: TireSwap
"""TireSwap - Stage 47: Rotating backups of the data file.

Backs up the data file after each save, keeping only the most recent N
copies.  Older backups are deleted so disk usage stays bounded.
"""
from __future__ import annotations

import os
import shutil
from datetime import datetime

DEFAULT_BACKUPS = 3


def rotate_backup(
    data_file: str,
    backup_dir: str | None = None,
    keep: int = DEFAULT_BACKUPS,
) -> list[str]:
    """Create a timestamped backup of ``data_file`` and prune old ones.

    Returns the list of backup paths that remain after pruning.
    """
    if not os.path.exists(data_file):
        return []

    if backup_dir is None:
        backup_dir = os.path.join(os.path.dirname(os.path.abspath(data_file)),
                                  ".tireswap_backups")
    os.makedirs(backup_dir, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    source = os.path.abspath(data_file)

    # Copy current data file into the backup directory.
    backup_path = os.path.join(backup_dir, f"data_{timestamp}.json")
    shutil.copy2(source, backup_path)

    # List existing backups sorted by creation time (newest first).
    backups = [
        os.path.join(backup_dir, name)
        for name in os.listdir(backup_dir)
        if name.startswith("data_") and name.endswith(".json")
    ]
    backups.sort(key=lambda p: os.path.getctime(p), reverse=True)

    # Keep only the most recent ``keep`` backups.
    for old in backups[keep:]:
        try:
            os.remove(old)
        except OSError:
            pass

    return backups
