# Minimum Spanning Tree Blitz: Fastest Solver Wins

[![make.fun competition](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![make.fun rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/izuen/mst-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![make.fun reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/izuen/mst-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

A make.fun entry for the **Minimum Spanning Tree Blitz: Fastest Solver Wins** bounty.

- `main.py` — an exact MST solver in Python 3.13, standard library only.
  It reads one graph from `/input/<id>.in` and writes the exact MST total
  weight (or `-1` when the graph is not connected) to `/output/<id>.out`.

Kruskal's algorithm with edges packed into single integers
(`(weight << 32) | (u << 16) | v`) so the sort runs on plain ints, plus
union-find with path halving and union by size. All 7 public examples pass;
the practice test (17,600 vertices, 50,600 edges) solves in ~0.12 s
including Python startup.

## License

MIT. See [LICENSE](LICENSE).
