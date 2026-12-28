# === Stage 83: События приложения ===
# Project: TireSwap
"""TireSwap stage 83: event system for tire-kit changes.

Defines a small self-contained event mechanism. Applications subscribe to
events and receive callbacks whenever a tire-kit changes. Standard library
only, no external references.
"""


class TireKitEvent:
    """Base class for all tire-kit application events."""

    name = "tire_kit"


class TireKitChanged(TireKitEvent):
    """Emit when a tire-kit's data (title, size, season, mileage) changes."""

    name = "tire_kit_changed"


class TireKitSubscribed(TireKitEvent):
    """Emit when an application subscribes to tire-kit events."""

    name = "tire_kit_subscribed"


class TireKitUnsubscribed(TireKitEvent):
    """Emit when an application unsubscribes from tire-kit events."""

    name = "tire_kit_unsubscribed"


class TireKitEventBus:
    """A simple event bus that dispatches events to subscribed handlers.

    Applications register handlers with :meth:`subscribe` and later invoke
    :meth:`emit` to notify them. Handlers are invoked in registration order.
    """

    def __init__(self):
        self._handlers = {}

    def subscribe(self, event, handler):
        """Register ``handler`` to be called for ``event`` changes."""
        self._handlers.setdefault(event, []).append(handler)
        return handler

    def unsubscribe(self, event, handler):
        """Remove a previously registered ``handler`` for ``event``."""
        if event in self._handlers:
            self._handlers[event].remove(handler)

    def emit(self, event, *args, **kwargs):
        """Deliver ``event`` to all handlers currently subscribed."""
        for handler in list(self._handlers.get(event, [])):
            handler(*args, **kwargs)


def make_event_bus():
    """Return a fresh, ready-to-use tire-kit event bus."""
    return TireKitEventBus()
