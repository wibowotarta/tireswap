# === Stage 61: Режим dry-run ===
# Project: TireSwap
def render_dry_run(changes: list) -> str:
    """Render a human-readable description of changes that would be applied."""
    lines = []
    for change in changes:
        verb, target, detail = change
        lines.append(f"  - {verb}: {target} ({detail})")
    if not lines:
        return "No changes would be applied."
    return "\n".join(lines)


def apply_or_simulate(store, operation, changes, dry_run=False):
    """Execute an operation or render what it would do in dry-run mode."""
    if dry_run:
        print(f"[DRY-RUN] Would apply changes:")
        print(render_dry_run(changes))
        return False

    for verb, target, detail in changes:
        if verb == "add":
            store.add(target, detail)
        elif verb == "update":
            store.update(target, detail)
        elif verb == "remove":
            store.remove(target)

    print(f"Changes applied: {len(changes)} operation(s).")
    return True
