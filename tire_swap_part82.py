# === Stage 82: Система плагинов ===
# Project: TireSwap
from typing import Callable, Dict, List, Any


PluginFunction = Callable[[Any], Any]
PluginRegistry = Dict[str, PluginFunction]


class PluginManager:
    """A simple plugin registry that stores extension functions by name
    and invokes them with a single argument."""

    def __init__(self) -> None:
        self._registry: PluginRegistry = {}

    def register(self, name: str, function: PluginFunction) -> None:
        if not callable(function):
            raise TypeError(f"Plugin '{name}' must be callable, got {type(function)}")
        self._registry[name] = function

    def has(self, name: str) -> bool:
        return name in self._registry

    def registered_names(self) -> List[str]:
        return list(self._registry.keys())

    def invoke(self, name: str, payload: Any) -> Any:
        if name not in self._registry:
            raise KeyError(f"Unknown plugin: {name!r}")
        return self._registry[name](payload)

    def clear(self) -> None:
        self._registry.clear()


def build_plugin_manager() -> PluginManager:
    manager = PluginManager()
    manager.register("season_summary", _season_summary)
    return manager


def _season_summary(payload: Dict[str, Any]) -> str:
    """Return a short human-readable summary for the given payload."""
    season = payload.get("season", "unknown")
    name = payload.get("name", "tire set")
    return f"{name} is equipped for the {season} season."


if __name__ == "__main__":
    pm = build_plugin_manager()
    print("Registered plugins:", pm.registered_names())
    print(pm.invoke("season_summary", {"name": "Winter Kit", "season": "winter"}))
    print(pm.invoke("season_summary", {"name": "Summer Kit", "season": "summer"}))
