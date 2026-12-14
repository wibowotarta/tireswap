# === Stage 59: Подкоманды argparse ===
# Project: TireSwap
import argparse
import sys


def build_parser():
    parser = argparse.ArgumentParser(
        prog="tireswap",
        description="TireSwap: seasonal tire swap tracking.",
    )
    subparsers = parser.add_subparsers(dest="entity")

    add = subparsers.add_parser("add", help="add a new tire set")
    add.add_argument("--name", required=True, help="set name")
    add.add_argument("--size", required=True, help="tire size")
    add.add_argument("--season", required=True, help="season")
    add.add_argument("--mileage", type=float, required=True, help="mileage")

    list_parser = subparsers.add_parser("list", help="list tire sets")

    show = subparsers.add_parser("show", help="show a tire set by id")
    show.add_argument("id", help="tire set id")

    return parser


def cmd_add(args):
    print(f"Added set: {args.name} {args.size} {args.season} {args.mileage} km")


def cmd_list(args):
    print("Tire sets:")
    print(f"  id={args.id} name={args.name} size={args.size} "
          f"season={args.season} mileage={args.mileage}")


def cmd_show(args):
    print(f"Set id={args.id} name={args.name} size={args.size} "
          f"season={args.season} mileage={args.mileage}")


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)

    actions = {
        "add": cmd_add,
        "list": cmd_list,
        "show": cmd_show,
    }

    handler = actions.get(args.entity)
    if handler is None:
        parser.print_help()
        return 1

    return handler(args)


if __name__ == "__main__":
    sys.exit(main())
