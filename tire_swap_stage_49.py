# === Stage 49: Миграции схемы ===
# Project: TireSwap
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Callable, Dict, List, Tuple


@dataclass
class SchemaVersion:
    version: int
    description: str


MIGRATION_REGISTRY: Dict[int, Callable[[List[SchemaVersion], str], str]] = {}


def register_migration(version: int) -> Callable[[Callable], Callable]:
    def decorator(func: Callable) -> Callable:
        MIGRATION_REGISTRY[version] = func
        return func

    return decorator


def apply_migration(
    source_version: int,
    target_version: int,
    schema_log: List[SchemaVersion],
    context: str,
) -> str:
    if source_version >= target_version:
        return f"MIGRATION_SKIPPED: {context} already at target version {target_version}"

    current = source_version
    while current < target_version:
        version = current + 1
        if version not in MIGRATION_REGISTRY:
            return f"MIGRATION_FAILED: no migration registered for version {version}"

        result = MIGRATION_REGISTRY[version](schema_log, context)
        if result:
            return result

        schema_log.append(SchemaVersion(version, f"Migrated to v{version}"))
        current = version

    return f"MIGRATION_OK: {context} migrated from v{source_version} to v{target_version}"


@register_migration(1)
def migrate_to_v1(schema_log: List[SchemaVersion], context: str) -> str:
    return (
        f"MIGRATION_FAILED: {context} cannot migrate to v1 "
        f"before initial schema v0 is established"
    )


@register_migration(2)
def migrate_to_v2(schema_log: List[SchemaVersion], context: str) -> str:
    return f"MIGRATION_OK: {context} schema upgraded to v2 with tire sets"


def build_migration_chain(
    base_versions: List[Tuple[int, str]],
) -> List[Tuple[int, str]]:
    ordered: List[Tuple[int, str]] = []
    seen: set = set()

    for version, context in base_versions:
        if version in seen:
            continue
        seen.add(version)
        ordered.append((version, context))

    ordered.sort(key=lambda item: item[0])

    chain: List[Tuple[int, str]] = []
    for version, context in ordered:
        chain.append((version, context))
        if version + 1 in MIGRATION_REGISTRY:
            chain.append((version + 1, f"{context} (auto)"))

    return chain


if __name__ == "__main__":
    log: List[SchemaVersion] = []
    outcome = apply_migration(0, 2, log, "TireSwap")
    print(outcome)
    for entry in log:
        print(entry)
