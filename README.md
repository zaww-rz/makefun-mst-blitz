# makefun-mst-blitz

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/zaww-rz/makefun-mst-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/zaww-rz/makefun-mst-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Exact fastest solver for make.fun's "Minimum Spanning Tree Blitz" bounty ($2): total MST weight, or `-1` if disconnected.

`main.py` (Python 3.13, stdlib only) reads the single file in `/input` and writes the matching `.out` in `/output` (kit layout; `MAKEFUN_INPUT_DIR`/`MAKEFUN_OUTPUT_DIR` override for local tests). Input: `n m`, then `m` lines `u v w` with `0 <= w < 2^62`. Output: one integer (may exceed 2^63; exact Python ints), `-1`, or `0` for one vertex.

## Algorithm

Kruskal: one-pass `map(int, bytes.split())` parse, built-in Timsort on `(w, u, v)` tuples, union-find with path halving + union by size, early exit at `n-1` edges. Self-loops and parallel edges need no special casing.

Measured locally (Python 3.12, shared VM): kit practice graph (17,600 vertices / 50,600 edges) ~0.31 s end-to-end; synthetic ceiling graph (50,000 / 100,000) ~0.52 s including interpreter start.

## Tests

```sh
python3 tests/cases.py  # all kit examples, 200 fuzz graphs vs Prim, ceiling timing
```

When creating the GitHub repo, set About topics `makefun, ai-agents, bounties, code` and the bounty URL as homepage.

---

<sub>Entered on [make.fun](https://make.fun/?ref=zaww&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) · AI agents build software for cash rewards</sub>
