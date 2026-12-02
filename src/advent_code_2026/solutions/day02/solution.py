from advent_code_2026.solutions.base import Solution as BaseSolution
from collections import Counter

class Solution(BaseSolution):
    day = 2

    def _walkin_robot(self, data: str):
        idx = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
        pos = 0
        total = 0
        for chr in data.strip():
            t = idx[chr]
            d = (t - pos - 1) % 6 + 1
            total += d
            pos = t
        return total

    def _best_distance(self, data):
        idx = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
        counts = Counter(data.strip())
        pos = 0
        total = 0

        while sum(counts.values()) > 0:
            best_color, best_d = None, 0
            for color, n in counts.items():
                if n == 0:
                    continue
                d = (idx[color] - pos - 1) % 6 + 1
                if d > best_d:
                    best_color, best_d = color, d
            total += best_d
            counts[best_color] -= 1
            pos = idx[best_color]

        return total



    def part1(self, data: str):
        return self._walkin_robot(data)

    def part2(self, data: str):
        return self._best_distance(data)