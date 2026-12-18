# === Stage 65: Шаблоны записей ===
# Project: TireSwap
from dataclasses import dataclass, field
from typing import Any


@dataclass
class TireKit:
    name: str
    size: str
    season: str
    mileage: float


@dataclass
class SeasonalTireKit(TireKit):
    """A TireKit tailored for a particular season."""
    season: str


def create_tire_kit(**fields: Any) -> TireKit:
    """Create a TireKit from keyword arguments.

    Any field that is not provided falls back to a sensible default so that
    callers can build kits quickly, e.g. create_tire_kit(name="Summer", size="195/65 R15").
    """
    defaults = {
        "name": "Unnamed",
        "size": "205/55 R16",
        "season": "All-season",
        "mileage": 0.0,
    }
    merged = {**defaults, **fields}
    return TireKit(**merged)


def create_kit_with_overrides(template: type, **fields: Any) -> Any:
    """Instantiate a template class, overriding fields with the given values.

    The template must expose a ``fields`` mapping describing its dataclass
    fields, as every dataclass does. Fields supplied in ``fields`` replace the
    defaults; everything else uses the template's declared defaults.
    """
    provided = {k: v for k, v in fields.items() if v is not None}
    resolved = {k: provided.get(k) for k in template.fields}
    return template(**resolved)


if __name__ == "__main__":
    base = create_tire_kit(name="Summer", size="195/65 R15", mileage=12000.0)
    print(base)

    summer = create_kit_with_overrides(
        SeasonalTireKit, name="Summer", size="205/55 R16", season="Summer"
    )
    print(summer)
