from advent_code_2026.solutions.base import Solution as BaseSolution
import math

class Solution(BaseSolution):
    day = 1

    def _ranked_ids(self, data: str, most_common: bool = True):
        counts: dict[int, int] = {}
        for line in data.splitlines():
            id_ = int(line)
            counts[id_] = counts.get(id_, 0) + 1
        ranked = sorted(counts.items(), key=lambda item: item[1], reverse=most_common)[:3]
        return [item[0] for item in ranked]

    def part1(self, data: str):
        return math.prod(self._ranked_ids(data, most_common=True))

    def part2(self, data: str):
        return math.prod(self._ranked_ids(data, most_common=False))