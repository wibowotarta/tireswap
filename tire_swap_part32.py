# === Stage 32: Текстовая гистограмма ===
# Project: TireSwap
from collections import Counter


def season_distribution(complete_sets):
    """Build a text histogram of the 'season' field values.

    Args:
        complete_sets: iterable of complete-set records, each exposing a
            'season' attribute or 'season' key.

    Returns:
        A single string with a text histogram using block characters.
    """
    counts = Counter()
    for record in complete_sets:
        season = record.get('season') if isinstance(record, dict) else record.season
        counts[season] += 1

    max_count = max(counts.values()) if counts else 0
    block = '█'
    lines = []
    for season in sorted(counts, key=lambda value: str(value)):
        count = counts[season]
        blocks = block * count
        lines.append(f'{season:<12} {blocks:<{max_count}} {count}')
    return '\n'.join(lines)


def season_distribution_chart(complete_sets):
    """Build a text histogram with proportional bar scaling.

    Args:
        complete_sets: iterable of complete-set records, each exposing a
            'season' attribute or 'season' key.

    Returns:
        A single string with a text histogram using block characters.
    """
    counts = Counter()
    for record in complete_sets:
        season = record.get('season') if isinstance(record, dict) else record.season
        counts[season] += 1

    max_count = max(counts.values()) if counts else 0
    scale = 20
    block = '█'
    empty = '░'
    lines = []
    for season in sorted(counts, key=lambda value: str(value)):
        count = counts[season]
        filled = int(count / max_count * scale)
        filled_blocks = block * filled
        empty_blocks = empty * (scale - filled)
        lines.append(f'{season:<12} {filled_blocks}{empty_blocks} {count}')
    return '\n'.join(lines)
