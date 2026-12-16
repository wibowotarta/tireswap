# === Stage 62: Подсказки команд ===
# Project: TireSwap
import difflib


def find_command_correction(input_text, valid_commands):
    """Return a spelling suggestion for a mistyped command name.

    Compares the user input against the list of valid command names and
    returns the closest match when it is good enough, otherwise returns
    None so the caller can show a generic error message.
    """
    if not input_text:
        return None

    best_match = difflib.get_close_matches(input_text, valid_commands, n=1, cutoff=0.8)
    if best_match:
        return best_match
    return None


def find_set_correction(input_text, valid_sets):
    """Return a spelling suggestion for a mistyped kit name.

    Kit names are usually free-form, so we use a lower cutoff and ask the
    caller to decide whether the suggestion is acceptable.
    """
    if not input_text:
        return None

    best_match = difflib.get_close_matches(input_text, valid_sets, n=1, cutoff=0.7)
    if best_match:
        return best_match
    return None


def suggest_correction(input_text, candidates):
    """Return the closest candidate to input_text or None.

    Generic helper used by both command and kit corrections. Falls back
    to None when no candidate is close enough to be useful.
    """
    if not input_text:
        return None
    best_match = difflib.get_close_matches(input_text, candidates, n=1, cutoff=0.8)
    return best_match or None


def format_suggestion(original, suggestion):
    """Build a friendly message when a correction is available."""
    if suggestion is None:
        return None
    return f'Did you mean "{suggestion}"?'


def format_no_suggestion(original):
    """Build a friendly message when no correction is available."""
    return f'Command "{original}" is not recognized.'
