"""Small reusable helpers shared by project modules and benchmark scripts."""

import csv
import statistics
import time
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "data"
REPORTS_DIR = PROJECT_ROOT / "reports"


def measure_time(function, *args, **kwargs):
    """Run a function once and return (result, elapsed_seconds)."""
    start = time.perf_counter()
    result = function(*args, **kwargs)
    return result, time.perf_counter() - start


def benchmark_function(function, *args, warmups=1, repeats=5, **kwargs):
    """Run warm-ups and repeated measurements; return result and timing stats."""
    if warmups < 0 or repeats < 1:
        raise ValueError("warmups must be >= 0 and repeats must be >= 1")
    for _ in range(warmups):
        function(*args, **kwargs)
    timings = []
    result = None
    for _ in range(repeats):
        start = time.perf_counter()
        result = function(*args, **kwargs)
        timings.append(time.perf_counter() - start)
    return result, {
        "mean_seconds": statistics.mean(timings),
        "median_seconds": statistics.median(timings),
        "stdev_seconds": statistics.pstdev(timings),
        "min_seconds": min(timings),
        "max_seconds": max(timings),
        "repeats": repeats,
    }


def write_csv(path, rows, fieldnames=None):
    """Write dictionaries to CSV, creating parent directories if needed."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    rows = list(rows)
    if not rows:
        if fieldnames is None:
            raise ValueError("fieldnames are required when rows is empty")
        with path.open("w", newline="", encoding="utf-8") as file:
            csv.DictWriter(file, fieldnames=fieldnames).writeheader()
        return path
    names = fieldnames or list(rows[0].keys())
    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=names)
        writer.writeheader()
        writer.writerows(rows)
    return path


def read_csv(path):
    """Read a CSV file as a list of dictionaries."""
    with Path(path).open("r", newline="", encoding="utf-8-sig") as file:
        return list(csv.DictReader(file))
