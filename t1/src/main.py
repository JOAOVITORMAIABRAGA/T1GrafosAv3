from union_find import UnionFind
import os


def solve():
    # Caminho do arquivo:
    # T1/dados/entradas_do_problema.txt
    base_dir = os.path.dirname(os.path.dirname(__file__))
    input_path = os.path.join(base_dir, "dados", "entradas_do_problema.txt")

    with open(input_path, "r") as file:
        data = file.read().strip().split()

    idx = 0
    outputs = []

    while True:
        n = int(data[idx])
        m = int(data[idx + 1])
        idx += 2

        if n == 0 and m == 0:
            break

        edges = []

        for _ in range(m):
            u = int(data[idx])
            v = int(data[idx + 1])
            w = int(data[idx + 2])
            idx += 3

            edges.append((w, u, v))

        # Ordena arestas por peso crescente
        edges.sort()

        uf = UnionFind(n)

        result = []

        for w, u, v in edges:

            # Se os vértices já estão conectados,
            # essa aresta é a mais pesada de algum ciclo
            if not uf.union(u, v):
                result.append(w)

        if result:
            outputs.append(" ".join(map(str, result)))
        else:
            outputs.append("forest")

    print("\n".join(outputs))


if __name__ == "__main__":
    solve()