#!/usr/bin/env python3
"""Minimum Spanning Tree solver (Kruskal) for make.fun program/v1.

Reads the single graph in /input/<id>.in and writes the MST total weight
(or -1 when the graph is not connected) to /output/<id>.out.

Speed notes: the whole input is parsed with C-level bytes.split + map(int),
edges are built with C-level zip of strided slices, sorted by the C Timsort,
and union-find runs inline with path halving and union by size. No I/O on
stdin/stdout; the program exits immediately after writing the answer.
"""

import os

INPUT_DIR = "/input"
OUTPUT_DIR = "/output"


def main():
    names = os.listdir(INPUT_DIR)
    in_path = os.path.join(INPUT_DIR, names[0])
    stem = names[0][:-3] if names[0].endswith(".in") else names[0]
    out_path = os.path.join(OUTPUT_DIR, stem + ".out")

    with open(in_path, "rb") as f:
        data = f.read()

    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]

    # Edges as (weight, u, v) triples, built with C-level zip over slices.
    # With m == 0 this is empty and the loop below is skipped, so a lone
    # vertex yields 0 and anything larger yields -1 with no special case.
    edges = list(zip(nums[4::3], nums[2::3], nums[3::3]))
    edges.sort()

    parent = list(range(n))
    size = [1] * n
    par = parent
    sz = size

    total = 0
    taken = 0
    need = n - 1

    for w, u, v in edges:
        if u == v:
            continue  # a loop can never join a spanning tree
        # Find root of u with path halving.
        while par[u] != u:
            par[u] = par[par[u]]
            u = par[u]
        ru = u
        # Find root of v with path halving.
        while par[v] != v:
            par[v] = par[par[v]]
            v = par[v]
        rv = v
        if ru != rv:
            if sz[ru] < sz[rv]:
                ru, rv = rv, ru
            par[rv] = ru
            sz[ru] += sz[rv]
            total += w
            taken += 1
            if taken == need:
                break

    answer = total if taken == need else -1
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(out_path, "w") as f:
        f.write(str(answer) + "\n")


if __name__ == "__main__":
    main()
