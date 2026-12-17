# === Stage 64: Отмена и повтор ===
# Project: TireSwap
from collections import deque


class OperationStack:
    def __init__(self):
        self._stack = deque()
        self._undo_stack = deque()

    def push(self, operation):
        self._stack.append(operation)

    def undo(self):
        if not self._stack:
            raise IndexError("No operation to undo")
        operation = self._stack.pop()
        self._undo_stack.append(operation)
        return operation

    def redo(self):
        if not self._undo_stack:
            raise IndexError("No operation to redo")
        operation = self._undo_stack.pop()
        self._stack.append(operation)
        return operation

    def has_undo(self):
        return bool(self._stack)

    def has_redo(self):
        return bool(self._undo_stack)

    def clear(self):
        self._stack.clear()
        self._undo_stack.clear()
