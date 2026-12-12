"""Minimum Spanning Tree Blitz — fastest exact solver (Python 3.13).
Revision note: Kruskal with path-halving union-find, fuzz-verified vs Prim.

Reads the single graph file in $MAKEFUN_INPUT_DIR (default /input) and
writes the answer to the matching .out file in $MAKEFUN_OUTPUT_DIR
(default /output), per the bounty kit: stdin is closed, stdout ignored.

Input:  "n m", then m lines "u v w" (undirected, 0 <= w < 2^62).
Output: total weight of a minimum spanning tree, or -1 if the graph
        is disconnected. One vertex answers 0. Sums may exceed 2^63;
        Python ints are exact.

Algorithm: Kruskal. Parse all ints in one C-speed pass
(map(int, bytes.split())), sort (w, u, v) tuples with the built-in
Timsort, then union-find with path halving and union by size, stopping
as soon as n-1 edges are taken. Self-loops and parallel edges are
handled naturally (a loop's endpoints always share a root).
"""

import os


def solve(data):
    a = list(map(int, data.split()))
    n = a[0]
    if n == 1:
        return "0\n"
    edges = list(zip(a[4::3], a[2::3], a[3::3]))
    edges.sort()
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for w, u, v in edges:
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
            total += w
            taken += 1
            if taken == need:
                return str(total) + "\n"
    return "-1\n"


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-2] + "out"), "w") as fh:
        fh.write(solve(data))


if __name__ == "__main__":
    main()
