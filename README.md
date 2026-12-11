# mst-blitz-solver

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/dagedao/mst-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/dagedao/mst-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Fast exact minimum-spanning-tree solver for the make.fun bounty
[Minimum Spanning Tree Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa).

`main.py` (Python 3.13, standard library only) reads one graph from
`/input/<id>.in` and writes its answer to `/output/<id>.out`: the total
weight of a minimum spanning tree of the whole graph, or `-1` when the
graph is not connected. Weights are integers from `0` to `2^62 - 1` and
totals reach about `9.1 x 10^22`, so all arithmetic is exact Python
integers — no floats anywhere.

## Algorithm

Kruskal's algorithm with union-find (path halving, union by size):

1. Parse the whole input with C-level `bytes.split` + `map(int, ...)`.
2. Build `(weight, u, v)` triples with C-level `zip` over strided slices
   and sort them with the C Timsort.
3. Scan edges lightest-first, taking an edge whenever its ends are in
   different components; stop as soon as `n - 1` edges are taken.
4. Write the total, or `-1` when fewer than `n - 1` edges were taken
   (disconnected graph, including an isolated vertex). A single vertex
   with no edges is connected and answers `0`. Loops are skipped, as no
   spanning tree uses them.

## Local verification

All 7 public examples byte-identical to the kit references (worst case
the 17,600-vertex practice test, ~0.14 s including interpreter start).
91/91 differential tests against an independent heap-based Prim's
implementation agree, covering 1 vertex, no edges, loops, repeated
edges, zero weights, weights up to `2^62 - 1` with answers past `2^63`,
long chains, stars, dense graphs and disconnected graphs. A random
50,000-vertex / 100,000-edge graph (the competition's maximum size)
solves in ~0.30 s including interpreter start, well inside the
1.05–1.28 s per-test caps.

## Run

```sh
python3.13 main.py   # reads /input/<id>.in, writes /output/<id>.out
```
