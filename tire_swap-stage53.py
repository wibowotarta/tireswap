# === Stage 53: Цветной вывод ===
# Project: TireSwap
import os

ANSI_COLORS = {
    "red": "\033[31m",
    "green": "\033[32m",
    "yellow": "\033[33m",
    "blue": "\033[34m",
    "magenta": "\033[35m",
    "cyan": "\033[36m",
    "white": "\033[37m",
    "reset": "\033[0m",
    "bold": "\033[1m",
}

_COLOR_ENABLED = os.environ.get("NO_COLOR") is None


def colorize(text, color):
    """Return text wrapped in ANSI color codes when colors are enabled.

    When the NO_COLOR environment variable is set, colors are disabled and
    the original text is returned unchanged.
    """
    if not _COLOR_ENABLED:
        return text
    start = ANSI_COLORS.get(color, "")
    end = ANSI_COLORS["reset"]
    return f"{start}{text}{end}"


def section(title):
    """Return a colored, bold section header for console output."""
    return colorize(f"\n{colorize(title, 'cyan')} {ANSI_COLORS['bold']}", "bold")


def status(message):
    """Return a green status line for successful operations."""
    return colorize(f"  {message}", "green")


def warning(message):
    """Return a yellow warning line for cautionary messages."""
    return colorize(f"  {message}", "yellow")


def error(message):
    """Return a red error line for failed operations."""
    return colorize(f"  {message}", "red")


def info(message):
    """Return an informational line in default terminal colors."""
    return f"  {message}"
