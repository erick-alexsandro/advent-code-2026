from __future__ import annotations

from typing import Any


class Solution:
    day: int = 0

    def __init__(self) -> None:
        if type(self).day == 0:
            raise NotImplementedError("subclass must set day")

    def part1(self, data: str) -> Any:
        raise NotImplementedError

    def part2(self, data: str) -> Any:
        raise NotImplementedError

    def read_input(self) -> str:
        from advent_code_2026.utils import read_input

        return read_input(self.day)
