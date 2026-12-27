# === Stage 81: Обработка ошибок верхнего уровня ===
# Project: TireSwap
import sys


class AppError(Exception):
    """Generic application error with a user-facing message and exit code."""

    def __init__(self, message, code=1):
        super().__init__(message)
        self.message = message
        self.code = code


class NotFoundError(AppError):
    """Raised when a referenced kit or record cannot be found."""

    def __init__(self, message, code=3):
        super().__init__(message, code)


class InvalidInputError(AppError):
    """Raised when user input does not meet validation rules."""

    def __init__(self, message, code=2):
        super().__init__(message, code)


class UsageError(AppError):
    """Raised when a command is invoked incorrectly."""

    def __init__(self, message, code=4):
        super().__init__(message, code)


def handle_exception(exc) -> int:
    """Print a friendly error message and return a process exit code."""
    if isinstance(exc, KeyboardInterrupt):
        print("\nCommand interrupted. Use 'exit' to quit.", file=sys.stderr)
        return 130

    if isinstance(exc, AppError):
        print(f"Error {exc.code}: {exc.message}", file=sys.stderr)
        return exc.code

    if isinstance(exc, ValueError):
        print(f"Invalid value: {exc}", file=sys.stderr)
        return 2

    if isinstance(exc, KeyError):
        print(f"Missing required field: {exc}", file=sys.stderr)
        return 2

    print(f"Unexpected error: {exc}", file=sys.stderr)
    return 1


def run_main(argv):
    """Dispatch the command, translating failures into exit codes."""
    try:
        return dispatch(argv)
    except InvalidInputError as exc:
        return handle_exception(exc)
    except NotFoundError as exc:
        return handle_exception(exc)
    except UsageError as exc:
        return handle_exception(exc)
    except Exception as exc:  # noqa: BLE001
        return handle_exception(exc)


def dispatch(argv):
    """Route the command line arguments to the appropriate handler."""
    if not argv:
        raise UsageError("No command provided. Usage: tireswap <command> [args]")
    command = argv[0].lower()
    if command in ("exit", "quit"):
        return 0
    if command in ("add", "list", "show", "swap", "help"):
        return getattr(sys.modules[__name__], f"_cmd_{command}")(argv[1:])
    raise UsageError(f"Unknown command: '{command}'. Run 'help' for usage.")


def _cmd_add(argv):
    try:
        name = argv[1] if len(argv) > 1 else ""
        size = argv[2] if len(argv) > 2 else ""
        season = argv[3] if len(argv) > 3 else ""
        mileage = int(argv[4]) if len(argv) > 4 else 0
        if not name or not size or not season:
            raise InvalidInputError("Kit name, size, and season are required.")
        if mileage < 0:
            raise InvalidInputError("Mileage cannot be negative.")
        return 0
    except (IndexError, ValueError) as exc:
        raise InvalidInputError(str(exc))


def _cmd_list(argv):
    return 0


def _cmd_show(argv):
    if not argv:
        raise UsageError("Please provide a kit identifier to show.")
    return 0


def _cmd_swap(argv):
    return 0


def _cmd_help(argv):
    return 0


def main() -> int:
    """Entry point: run the dispatcher and propagate its exit code."""
    return run_main(sys.argv[1:])


if __name__ == "__main__":
    sys.exit(main())
