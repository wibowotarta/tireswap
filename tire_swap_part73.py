# === Stage 73: Тесты граничных случаев ===
# Project: TireSwap
import datetime


def is_valid_date(value):
    if not isinstance(value, str):
        return False
    try:
        datetime.datetime.strptime(value, "%Y-%m-%d")
        return True
    except (ValueError, TypeError):
        return False


def normalize_text(value, max_length):
    if value is None:
        return ""
    text = str(value).strip()
    if len(text) > max_length:
        text = text[:max_length]
    return text


def clamp_mileage(value, minimum, maximum):
    if value is None:
        return minimum
    try:
        number = int(value)
    except (ValueError, TypeError):
        return minimum
    return max(minimum, min(maximum, number))


def validate_kit(name, size, season, mileage):
    name = normalize_text(name, 100)
    size = normalize_text(size, 50)
    season = normalize_text(season, 50)
    mileage = clamp_mileage(mileage, 0, 10_000_000)
    return {
        "name": name,
        "size": size,
        "season": season,
        "mileage": mileage,
    }


def validate_change(date_str, service_text, max_date_str, max_service_text):
    date = None
    if is_valid_date(date_str):
        date = datetime.datetime.strptime(date_str, "%Y-%m-%d").date()
    service = normalize_text(service_text, max_service_text)
    return {
        "date": date,
        "service": service,
        "date_valid": date is not None,
    }
