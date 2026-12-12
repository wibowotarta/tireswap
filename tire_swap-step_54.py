# === Stage 54: Настройки приложения ===
# Project: TireSwap
from dataclasses import dataclass, field
from typing import Any, Dict


DEFAULTS = {
    "language": "ru",
    "currency": "RUB",
    "timezone": "Europe/Moscow",
    "max_appointments_per_day": 20,
    "storage_capacity_kg": 5000,
    "default_mileage": 0,
    "season": "summer",
}


@dataclass
class Settings:
    language: str = DEFAULTS["language"]
    currency: str = DEFAULTS["currency"]
    timezone: str = DEFAULTS["timezone"]
    max_appointments_per_day: int = DEFAULTS["max_appointments_per_day"]
    storage_capacity_kg: int = DEFAULTS["storage_capacity_kg"]
    default_mileage: int = DEFAULTS["default_mileage"]
    season: str = DEFAULTS["season"]

    def __post_init__(self) -> None:
        self._validate()

    def _validate(self) -> None:
        valid_languages = {"ru", "en", "uk"}
        valid_seasons = {"summer", "winter"}
        valid_currencies = {"RUB", "USD", "EUR"}

        if self.language not in valid_languages:
            self.language = DEFAULTS["language"]

        if self.season not in valid_seasons:
            self.season = DEFAULTS["season"]

        if self.currency not in valid_currencies:
            self.currency = DEFAULTS["currency"]

        if self.max_appointments_per_day < 0:
            self.max_appointments_per_day = DEFAULTS["max_appointments_per_day"]

        if self.storage_capacity_kg < 0:
            self.storage_capacity_kg = DEFAULTS["storage_capacity_kg"]

        if self.default_mileage < 0:
            self.default_mileage = DEFAULTS["default_mileage"]


def merge_settings(overrides: Dict[str, Any], source: Settings) -> Settings:
    new = Settings()
    for key, value in overrides.items():
        if key in Settings.__dataclass_fields__:
            setattr(new, key, value)
    new._validate()
    return new


if __name__ == "__main__":
    settings = Settings()
    print(f"Language: {settings.language}")
    print(f"Season: {settings.season}")
    print(f"Currency: {settings.currency}")

    custom = merge_settings(
        {"language": "invalid", "max_appointments_per_day": -5},
        settings,
    )
    print(f"Custom language: {custom.language}")
    print(f"Custom appointments: {custom.max_appointments_per_day}")
