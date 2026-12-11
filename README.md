[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

[![Rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/calebakinjomo/mst-blitz-fastest-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![Reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/calebakinjomo/mst-blitz-fastest-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

# Minimum Spanning Tree Blitz — Fastest Solver

A fast exact MST solver in pure Python 3 (standard library only), written for the
[make.fun bounty](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa).

## Algorithm

Kruskal's algorithm with three speed choices:

- **Column-wise fast parse** — the whole input is read as bytes, split once,
  and each column (`u`, `v`, `w`) is converted with a single `map(int, ...)`
  over its strided slice, avoiding per-edge Python loops.
- **Index sort** — edges are ordered with `sorted(range(m), key=ws.__getitem__)`
  instead of building and sorting `(w, u, v)` tuples, so the sort compares
  weights only and never materialises edge tuples.
- **Single-list union-find** — `parent[x] < 0` means `x` is a root and
  `-parent[x]` is its tree size, so union-by-size needs no second list;
  finds use iterative path halving. The loop stops as soon as `n - 1` edges
  are taken, and `m < n - 1` bails out before parsing any edge.

All arithmetic is exact Python integers — no floats anywhere — so weights up
to `2^62 - 1` and totals past `2^63` are exact. Loops are skipped, repeated
edges are handled naturally by the sort order, weight-0 edges are taken, and
a disconnected graph (including an isolated vertex, `n = 1` with only loops,
or `m = 0` with `n > 1`) yields `-1`. `n = 1` yields `0`. Output is
deterministic: repeated runs are byte-identical.

## How to run

```sh
python3 main.py
```

The grader mounts one test case at `/input/<id>.in` (the only file in
`/input`) with standard input closed; the program writes the answer (the MST
weight, or `-1` if the graph is disconnected) to `/output/<id>.out`.

## Benchmarks

Median wall time over 5 runs per case, run grader-style (fresh `/input` +
`/output`, `python3 main.py`, stdin closed) on this machine (Python 3.12.3;
the grader uses Python 3.13, so compare only with the baseline measured
beside it). The do-nothing control costs ~0.025 s per run (interpreter
start), included in every number below. Hidden-test caps are 1.05–1.28 s.

| case | solver | plain Kruskal baseline | speedup |
| --- | --- | --- | --- |
| p1-practice (17,600 v, 50,600 e) | 0.119 s | 0.164 s | 1.38× |
| g1-dense (390 v, 77,865 e) | 0.119 s | 0.195 s | 1.64× |
| g2-repweights (27,720 v, 87,120 e, weights 1–3) | 0.110 s | 0.251 s | 2.28× |
| g3-chain (49,800 v, 59,001 e) | 0.137 s | 0.194 s | 1.42× |
| g4-star (39,600 v, 58,079 e) | 0.123 s | 0.178 s | 1.45× |
| g5-disc-one (21,120 v, 60,720 e, disconnected) | 0.137 s | 0.214 s | 1.56× |
| g6-loops-repeats (17,160 v, 55,474 e) | 0.121 s | 0.150 s | 1.24× |
| g7-zeros-giants (21,120 v, 60,720 e) | 0.114 s | 0.166 s | 1.46× |
| g8-disc-two (49,800 v, 59,000 e, disconnected) | 0.144 s | 0.199 s | 1.38× |
| g9-max-random (50,000 v, 100,000 e) | 0.236 s | 0.325 s | 1.38× |

Correctness: all 7 public examples byte-exact against the kit reference,
12 generated limit-shape cases matching an independent Prim's implementation,
and 12 extra edge cases (loops-only, all-duplicate edges, `2^62 - 1`
weights, isolated vertices, `n = 50,000, m = 0`) all correct.

## License

MIT — see [LICENSE](LICENSE).
