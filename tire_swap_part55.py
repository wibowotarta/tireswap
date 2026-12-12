# === Stage 55: Настройки из окружения ===
# Project: TireSwap
import os
from pathlib import Path


PROJECT_PREFIX = "TIRE_SWAP"


def load_settings() -> dict:
    """Load project settings from environment variables."""
    settings = {
        "prefix": PROJECT_PREFIX,
        "storage_dir": os.getenv(f"{PROJECT_PREFIX}_STORAGE_DIR", str(Path.cwd() / "storage")),
        "max_mileage": int(os.getenv(f"{PROJECT_PREFIX}_MAX_MILEAGE", "100000")),
        "seasons": os.getenv(f"{PROJECT_PREFIX}_SEASONS", "summer,winter").split(","),
        "sizes": os.getenv(f"{PROJECT_PREFIX}_SIZES", "195/65 R15,205/55 R16").split(","),
        "service_phone": os.getenv(f"{PROJECT_PREFIX}_SERVICE_PHONE", "+70000000000"),
    }
    return settings


def get_env(prefix: str, key: str, default: str = "") -> str:
    """Retrieve a single environment value using the given prefix."""
    value = os.getenv(f"{prefix}_{key}", default)
    return value


def set_env(prefix: str, key: str, value: str) -> None:
    """Set an environment value using the given prefix."""
    os.environ[f"{prefix}_{key}"] = value


if __name__ == "__main__":
    for name, value in load_settings().items():
        print(f"{name}={value}")
