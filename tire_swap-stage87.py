# === Stage 87: Версия и список изменений ===
# Project: TireSwap
VERSION = "1.0.0"

CHANGES = [
    ("1.0.0", "Initial release: TireSet and TireSwap entities, run tracking."),
    ("1.0.1", "Added seasonal swap records and storage location fields."),
    ("1.0.2", "Added service appointment records with timestamps."),
    ("1.0.3", "Added VERSION constant and project CHANGELOG structure."),
]


def print_version():
    print("TireSwap version:", VERSION)


def print_changes():
    print("Project changes:")
    for version, description in CHANGES:
        print(f"  {version}: {description}")


if __name__ == "__main__":
    print_version()
    print_changes()
