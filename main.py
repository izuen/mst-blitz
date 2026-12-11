"""Minimum Spanning Tree solver for the make.fun MST Blitz bounty.

Reads one graph from /input/<id>.in and writes the exact MST total weight
(or -1 when the graph is not connected) to /output/<id>.out.

Method: Kruskal with edges packed into single integers for a fast sort,
plus union-find with path halving and union by size. Python 3.13 stdlib only.
"""

import os

MASK16 = (1 << 16) - 1


def main():
    names = os.listdir("/input")
    name = names[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()

    # Parse lazily: the token stream is consumed once, with no intermediate
    # list of all integers (up to ~300k of them at the limits).
    it = map(int, data.split())
    n = next(it)
    next(it)  # m: edge count, not needed beyond the token stream itself

    # Pack each non-loop edge into one int: (weight << 32) | (u << 16) | v.
    # Vertices are < 50000 < 2**16, weights < 2**62, so sorting the packed
    # ints orders edges by weight (ties broken by endpoints, irrelevant).
    edges = []
    append = edges.append
    for u, v, w in zip(it, it, it):
        if u != v:
            append((w << 32) | (u << 16) | v)
    edges.sort()

    parent = list(range(n))
    size = [1] * n

    total = 0
    taken = 0
    need = n - 1

    for e in edges:
        u = (e >> 16) & MASK16
        v = e & MASK16

        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]

        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += e >> 32
            taken += 1
            if taken == need:
                break

    answer = total if taken == need else -1

    os.makedirs("/output", exist_ok=True)
    stem = name[:-3] if name.endswith(".in") else name
    with open("/output/" + stem + ".out", "w") as f:
        f.write(str(answer) + "\n")


if __name__ == "__main__":
    main()
