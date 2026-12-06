from advent_code_2026.solutions.base import Solution as BaseSolution

class Solution(BaseSolution):
    day = 3

    def forma_quadrado(self, arvores, r, c, k):
        return (
            (r, c) in arvores and
            (r, c + k) in arvores and
            (r + k, c) in arvores and
            (r + k, c + k) in arvores 
        )

    def _contar(self, mapa):
        arvores = set()
        for r, linha in enumerate(mapa):
            for c, letra in enumerate(linha):
                if letra == "#":
                    arvores.add((r, c))

        total = 0
        n = len(mapa)
        for (r, c) in arvores:
            for k in range(1, n):
                if self.forma_quadrado(arvores, r, c, k):
                    total = total + 1
        return total


    def part1(self, data: str):
        mapa = data.splitlines()
        return self._contar(mapa)
        

    def part2(self, data: str):
        print("")