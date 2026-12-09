[![Shortest Path Blitz: Fastest Solver Wins](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![Rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/littlepxyek-crypto/shortest-path-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![Reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/littlepxyek-crypto/shortest-path-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

# Shortest Path Blitz

An exact shortest-path solver for the make.fun bounty *Shortest Path Blitz: Fastest Solver Wins*. `main.py` reads the one case in `/input` and writes one answer per query to `/output`: the exact minimum total weight of a directed path, or `-1` when the target is unreachable.

## How it is scored, and how the solver answers

**First, exactness on every test.** Answers are compared line by line as exact integers, and true distances pass 2^53, so all arithmetic is Python integers — never floats. Parallel edges, self-loops, zero-weight edges and zero cycles are all kept and handled; unreachable means `-1`, and a query from a node to itself is `0`. The solver was verified against an independent naive implementation on hundreds of randomized graphs and against all four public examples, including the 13,003-node practice test.

**Then, least CPU time.** The work is organized the way the tests demand:

1. **One search per distinct source.** Queries are grouped by source, and each source runs a single Dijkstra search with a binary heap. A target asked twice from the same source is settled once and answered twice — one hidden test asks 50,000 queries over only 25 pairs.
2. **Early stop.** A search ends the moment every distinct target of its source is settled; it never explores past the last target asked.
3. **No per-source allocation.** Distances live in one flat array guarded by a generation stamp, so opening a new source costs nothing per node — one hidden test asks from 291 different sources.
4. **Flat CSR adjacency.** Edges are stored as offset, target and weight arrays built in two passes, so the inner loop walks contiguous ranges with no per-node objects.

## The program

`main.py` is a single self-contained file using only the Python standard library. It runs once per test case under Python 3.13:

```sh
python3 -P -s main.py   # reads /input/<id>.in, writes /output/<id>.out
```

Local timings (this machine, Python 3.13): the practice test completes in about 0.14 s wall against its 1.6 s cap, and generated stand-ins for each hidden-test shape — sparse random, long heavy chain, wide fan-out, repeated pairs, zero-weight ties, road grid, many sources, no edges — all finish between 0.02 s and 0.15 s.

## License

MIT — see `LICENSE`.
