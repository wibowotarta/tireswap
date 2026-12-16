# === Stage 63: Справка по командам ===
# Project: TireSwap
HELP_COMMANDS = {
    "add": "Add a tire kit set.",
    "add-set": "Add a tire kit set.",
    "run": "Log mileage for a kit set.",
    "store": "Record storage location for a kit set.",
    "swap": "Record a seasonal tire change.",
    "service": "Book a service appointment.",
    "list": "List all kit sets.",
    "show": "Show details of a single kit set.",
    "stats": "Show statistics for a kit set.",
    "help": "Show this help message.",
}

HELP_EXAMPLES = {
    "add": "python tire_swap.py add-set Snow 195/65 R15 5000",
    "run": "python tire_swap.py run Snow 12000",
    "store": "python tire_swap.py store Snow Garage",
    "swap": "python tire_swap.py swap Snow Summer",
    "service": "python tire_swap.py service Snow 2025-06-15 10:30",
    "list": "python tire_swap.py list",
    "show": "python tire_swap.py show Snow",
    "stats": "python tire_swap.py stats Snow",
    "help": "python tire_swap.py help",
}
