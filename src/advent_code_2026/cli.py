import sys

from advent_code_2026.utils import load_solution, timer


def main(argv=None) -> None:
    argv = list(sys.argv[1:] if argv is None else argv)
    if not argv:
        print("Usage: advent-code-2026 <day>")
        raise SystemExit(2)
    try:
        day = int(argv[0])
    except ValueError:
        print(f"Invalid day: {argv[0]!r}")
        raise SystemExit(2)
    solution = load_solution(day)
    data = solution.read_input()
    print(f"Day {day}:")
    print(f"  Part 1: {timer(solution.part1)(data)}")
    print(f"  Part 2: {timer(solution.part2)(data)}")
