from __future__ import annotations

import time
from importlib import import_module
from pathlib import Path
from typing import Callable

SOLUTIONS_DIR = Path(__file__).resolve().parent / "solutions"


def load_solution(day: int):
    """Import and instantiate the Solution class for a given day."""
    module = import_module(f"advent_code_2026.solutions.day{day:02d}.solution")
    return module.Solution()


def read_input(day: int) -> str:
    """Read the puzzle input for a day from solutions/dayNN/input.txt."""
    path = SOLUTIONS_DIR / f"day{day:02d}" / "input.txt"
    return path.read_text()


def timer(func: Callable) -> Callable:
    """Print how long a function took to run (milliseconds)."""

    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"  ({elapsed * 1000:.2f} ms)")
        return result

    return wrapper