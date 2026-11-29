# === Stage 30: Остаток протектора ===
# Project: TireSwap
from dataclasses import dataclass


@dataclass
class TireKit:
    name: str
    size: str
    season: str
    mileage: float
    tread_wear_per_1000_km: float = 1.5
    tread_limit_mm: float = 1.6
    initial_tread_mm: float = 8.0

    def estimate_tread_from_mileage(self) -> float:
        consumed = self.tread_wear_per_1000_km * self.mileage / 1000.0
        remaining = self.initial_tread_mm - consumed
        return max(0.0, remaining)

    def tread_status(self, tread_mm: float) -> str:
        if tread_mm <= self.tread_limit_mm:
            return "REPLACE_NOW"
        if tread_mm <= self.initial_tread_mm * 0.5:
            return "LOW_TREAD"
        return "OK"


def evaluate_tread(
    name: str,
    size: str,
    season: str,
    mileage: float,
    wear_per_1000_km: float = 1.5,
    tread_limit_mm: float = 1.6,
    initial_tread_mm: float = 8.0,
) -> dict:
    kit = TireKit(
        name=name,
        size=size,
        season=season,
        mileage=mileage,
        tread_wear_per_1000_km=wear_per_1000_km,
        tread_limit_mm=tread_limit_mm,
        initial_tread_mm=initial_tread_mm,
    )
    tread_mm = kit.estimate_tread_from_mileage()
    status = kit.tread_status(tread_mm)
    return {
        "name": name,
        "size": size,
        "season": season,
        "mileage": mileage,
        "estimated_tread_mm": round(tread_mm, 2),
        "tread_limit_mm": tread_limit_mm,
        "status": status,
    }


def main() -> None:
    result = evaluate_tread(
        name="Summer Set",
        size="205/55 R16",
        season="summer",
        mileage=12000,
        wear_per_1000_km=1.5,
    )
    print(result)


if __name__ == "__main__":
    main()
