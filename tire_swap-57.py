# === Stage 57: Журнал действий ===
# Project: TireSwap
import logging

logger = logging.getLogger("tireswap")
logger.setLevel(logging.DEBUG)

stream_handler = logging.StreamHandler()
formatter = logging.Formatter("%(asctime)s [%(levelname)s] %(message)s")
stream_handler.setFormatter(formatter)
logger.addHandler(stream_handler)

console_handler = logging.StreamHandler()
console_handler.setLevel(logging.WARNING)
console_formatter = logging.Formatter("%(levelname)s: %(message)s")
console_handler.setFormatter(console_formatter)
logger.addHandler(console_handler)


def set_level(level) -> None:
    logger.setLevel(level)


def set_format(fmt: str) -> None:
    for handler in logger.handlers:
        handler.setFormatter(logging.Formatter(fmt))


def log_action(action: str, module: str) -> None:
    logger.info("Action: %s (module: %s)", action, module)


def log_info(module: str, message: str) -> None:
    logger.info("module: %s - %s", module, message)


def log_warning(module: str, message: str) -> None:
    logger.warning("module: %s - %s", module, message)


def log_error(module: str, message: str) -> None:
    logger.error("module: %s - %s", module, message)


def log_debug(module: str, message: str) -> None:
    logger.debug("module: %s - %s", module, message)


def log_success(module: str, message: str) -> None:
    logger.info("SUCCESS [%s]: %s", module, message)


def log_failure(module: str, message: str) -> None:
    logger.warning("FAILURE [%s]: %s", module, message)


def log_rotation(change: str, from_season: str, to_season: str, module: str) -> None:
    logger.info("Rotation: %s from %s to %s", change, from_season, to_season)
