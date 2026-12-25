# === Stage 77: Замеры производительности ===
# Project: TireSwap
import time

SAMPLE = 1000


def build_demo_records(count: int = SAMPLE) -> list[dict]:
    """Build a list of demo records for benchmarking."""
    records = []
    for i in range(count):
        records.append({
            "id": i,
            "kit_name": f"Kit {i % 20}",
            "size": f"R{i % 10}",
            "season": "summer" if i % 2 == 0 else "winter",
            "mileage": i * 1000,
        })
    return records


def time_operation(name: str, func, *args, **kwargs) -> float:
    """Time execution of a function and return elapsed seconds."""
    start = time.perf_counter()
    result = func(*args, **kwargs)
    elapsed = time.perf_counter() - start
    print(f"{name}: {elapsed:.6f}s")
    return elapsed


def benchmark(records: list[dict]) -> None:
    """Run timing measurements over the given records."""
    time_operation("lookup by id", lambda: [r for r in records if r["id"] == 0])
    time_operation("lookup by name", lambda: [r for r in records if r["kit_name"] == "Kit 0"])
    time_operation("filter by season", lambda: [r for r in records if r["season"] == "summer"])
    time_operation("filter by size", lambda: [r for r in records if r["size"] == "R0"])
    time_operation("sort by mileage", lambda: sorted(records, key=lambda r: r["mileage"]))
    time_operation("compute total mileage", lambda: sum(r["mileage"] for r in records))
    time_operation("count records", lambda: len(records))


if __name__ == "__main__":
    data = build_demo_records(SAMPLE)
    benchmark(data)
