# === Stage 76: Проверка целостности ===
# Project: TireSwap
import datetime
import re


def normalize_season(season: str) -> str:
    """Return a canonical season label from a user-provided string."""
    if not isinstance(season, str):
        raise TypeError("season must be a string")
    normalized = season.strip().lower()
    if normalized in ("зима", "winter"):
        return "winter"
    if normalized in ("лето", "summer"):
        return "summer"
    raise ValueError(f"unknown season: {season!r}")


def normalize_size(size: str) -> str:
    """Return a normalized tire size string."""
    if not isinstance(size, str):
        raise TypeError("size must be a string")
    cleaned = size.strip()
    if not re.match(r"^\d{2,3}\/\d{2,3}R\d{2}$", cleaned):
        raise ValueError(f"invalid size format: {size!r}")
    return cleaned.upper()


class TireKit:
    def __init__(self, name, size, season, mileage):
        self.name = name
        self.size = size
        self.season = season
        self.mileage = mileage

    def validate(self):
        """Raise on logically invalid state, otherwise return True."""
        if not self.name or not self.name.strip():
            raise ValueError("name must not be empty")
        normalize_size(self.size)
        normalize_season(self.season)
        if not isinstance(self.mileage, (int, float)) or self.mileage < 0:
            raise ValueError("mileage must be a non-negative number")
        return True

    def to_dict(self):
        return {
            "name": self.name,
            "size": self.size,
            "season": self.season,
            "mileage": self.mileage,
        }


def correct_mileage(kit: TireKit, target: float) -> float:
    """
    Auto-fix common mileage problems:
    - clamp negative values to zero
    - round to whole kilometers
    """
    if not isinstance(target, (int, float)):
        raise TypeError("target mileage must be a number")
    if target < 0:
        return 0.0
    return round(float(target))


def swap_season(kit: TireKit, new_season: str) -> None:
    """Update the season of a kit and validate the result."""
    kit.season = normalize_season(new_season)
    kit.validate()


def check_integrity(kits) -> list:
    """
    Inspect a collection of TireKit instances and return a list of
    correction actions. Each action is a tuple describing the fix.
    """
    actions = []
    for index, kit in enumerate(kits):
        if not isinstance(kit, TireKit):
            actions.append((index, "type", "expected TireKit instance"))
            continue
        try:
            kit.validate()
        except ValueError as exc:
            actions.append((index, "invalid", str(exc)))
        else:
            if kit.mileage < 0:
                actions.append((index, "mileage", correct_mileage(kit, 0.0)))
    return actions


def apply_corrections(kits) -> list:
    """Apply mileage corrections in place and return updated kits."""
    for kit in kits:
        if isinstance(kit, TireKit) and kit.mileage < 0:
            kit.mileage = correct_mileage(kit, 0.0)
    return kits


if __name__ == "__main__":
    demo = [
        TireKit("Winter Set", "195/65 R15", "winter", 12000),
        TireKit("Summer Set", "205/55 R16", "summer", -500),
        TireKit("Broken Kit", "225/45 R17", "autumn", 3000),
    ]
    for kit in demo:
        print(kit.to_dict())
    print("Actions:", check_integrity(demo))
    apply_corrections(demo)
    for kit in demo:
        print(kit.to_dict())
