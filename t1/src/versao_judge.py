import time


class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, a, b):
        ra = self.find(a)
        rb = self.find(b)

        if ra == rb:
            return False

        if self.rank[ra] < self.rank[rb]:
            self.parent[ra] = rb
        elif self.rank[ra] > self.rank[rb]:
            self.parent[rb] = ra
        else:
            self.parent[rb] = ra
            self.rank[ra] += 1

        return True


def solve(cases):
    outputs = []

    for n, m, edges in cases:

        # Ordena pelo peso
        edges.sort()

        uf = UnionFind(n)

        result = []

        for w, u, v in edges:
            # Se já estão conectados,
            # essa aresta é a mais pesada de algum ciclo
            if not uf.union(u, v):
                result.append(w)

        if result:
            outputs.append(" ".join(map(str, result)))
        else:
            outputs.append("forest")

    return outputs


# =========================
# ENTRADAS HARD CODED
# =========================

cases = [
    (
        3,
        3,
        [
            (1, 0, 1),
            (2, 1, 2),
            (3, 2, 0)
        ]
    ),

    (
        4,
        5,
        [
            (1, 0, 1),
            (2, 1, 2),
            (3, 2, 3),
            (4, 3, 1),
            (0, 0, 2)
        ]
    ),

    (
        3,
        1,
        [
            (1, 0, 1)
        ]
    )
]

# =========================
# EXECUÇÃO
# =========================

inicio = time.perf_counter()

resultado = solve(cases)

fim = time.perf_counter()

# =========================
# SAÍDA
# =========================

for linha in resultado:
    print(linha)

print(f"\nTempo: {(fim - inicio) * 1000:.4f} ms")