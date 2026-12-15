# === Stage 60: Подкоманды изменения ===
# Project: TireSwap
def cmd_edit(args, kits, swaps):
    kits = _load_kits(kits)
    target = _find_kit(kits, args.name)
    if target is None:
        print(f"Kit '{args.name}' not found.")
        return 1
    target['size'] = args.size
    target['season'] = args.season
    target['mileage'] = args.mileage
    _save_kits(kits)
    print(f"Kit '{args.name}' updated: size={args.size}, season={args.season}, mileage={args.mileage}.")
    return 0


def cmd_delete(args, kits, swaps):
    kits = _load_kits(kits)
    removed = _remove_kit(kits, args.name)
    _save_kits(kits)
    if not removed:
        print(f"Kit '{args.name}' not found.")
        return 1
    print(f"Kit '{args.name}' deleted.")
    return 0


def cmd_report(args, kits, swaps):
    kits = _load_kits(kits)
    _print_report(kits, swaps)
    return 0


def _load_kits(kits):
    if not isinstance(kits, dict):
        kits = {}
    return kits


def _find_kit(kits, name):
    for key, kit in kits.items():
        if kit.get('name') == name:
            return kit
    return None


def _remove_kit(kits, name):
    for key, kit in list(kits.items()):
        if kit.get('name') == name:
            del kits[key]
            return True
    return False


def _print_report(kits, swaps):
    if not kits:
        print("No kits available.")
        return
    print("=== TireSwap Report ===")
    for key, kit in sorted(kits.items(), key=lambda kv: kv[1]['name'].lower()):
        print(f"Kit: {kit['name']}")
        print(f"  Size: {kit.get('size', 'N/A')}")
        print(f"  Season: {kit.get('season', 'N/A')}")
        print(f"  Mileage: {kit.get('mileage', 'N/A')}")
        count = sum(1 for s in swaps.values() if s.get('kit') == key)
        print(f"  Swaps performed: {count}")
    print("=== End of Report ===")
