# === Stage 58: Буфер журнала ===
# Project: TireSwap
# TireSwap - in-memory bounded journal for change records
# Stage 58: bounded buffer of recent log messages


class TireLog:
    """A fixed-size circular buffer of recent change-log messages."""

    def __init__(self, capacity: int = 20):
        if capacity <= 0:
            raise ValueError("capacity must be positive")
        self._capacity = capacity
        self._buffer = []

    def add(self, message: str) -> None:
        """Append a message, discarding the oldest entry when full."""
        self._buffer.append(message)
        if len(self._buffer) > self._capacity:
            self._buffer.pop(0)

    def __len__(self) -> int:
        return len(self._buffer)

    def __iter__(self):
        return iter(self._buffer)

    def peek(self) -> str | None:
        """Return the most recent message without removing it."""
        return self._buffer[-1] if self._buffer else None

    def clear(self) -> None:
        self._buffer.clear()

    def snapshot(self) -> list[str]:
        return list(self._buffer)
