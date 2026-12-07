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

    def forma_inclinado(self, arvores, r, c, a, b):
        return (
            (r, c) in arvores and
            (r + a, c + b) in arvores and
            (r + b, c - a) in arvores and
            (r + a + b, c + b - a) in arvores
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

    def _arvores(self, mapa):
        arvores = set()
        for r, linha in enumerate(mapa):
            for c, letra in enumerate(linha):
                if letra == "#":
                    arvores.add((r, c))
        return arvores

    def _contar_inclinados(self, mapa):
        arvores = self._arvores(mapa)
        limite = max(len(mapa), len(mapa[0]))
        total = 0
        for (r, c) in arvores:
            for a in range(1, limite):
                for b in range(0, limite - a):
                    if self.forma_inclinado(arvores, r, c, a, b):
                        total = total + 1
        return total

    def part1(self, data: str):
        mapa = data.splitlines()
        return self._contar(mapa)
        

    def part2(self, data: str):
        mapa = data.splitlines()
        return self._contar_inclinados(mapa)