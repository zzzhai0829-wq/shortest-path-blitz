# Shortest Path Blitz: Fastest Solver Wins

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/zzzhai0829-wq/shortest-path-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/zzzhai0829-wq/shortest-path-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Entry for the [Shortest Path Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6) bounty on make.fun.

An exact single-source shortest path solver in Python 3.13, standard
library only. It reads one case from `/input/<id>.in` and writes its
answers to `/output/<id>.out` (standard input is closed on the grader).
Scoring is by least CPU time among entries that pass every hidden case,
so the solver is built to do no work it does not need.

## Run it

```sh
python3 main.py
```

On the grader the case is read from `/input/<id>.in` and the answers are
written to `/output/<id>.out`; locally, without `/input`, the program
reads stdin and writes stdout.

Input format: first line `N M Q`, then `M` lines `u v w` (a directed
edge from `u` to `v` of weight `w`), then `Q` lines `s t` (one query
each). Output: one line per query in input order, the least total weight
of a directed path from `s` to `t`, or `-1` when `t` cannot be reached
from `s`; `s == t` answers `0`. Answers are exact integers (they can
pass 2**53), so all arithmetic is integer arithmetic -- no floats.

## How it solves

Dijkstra with a binary heap (`heapq`), once per distinct source among
the queries, stopping as soon as every target asked from that source is
settled:

- **No work per query.** Queries are grouped by source, so 50,000
  queries from 2 sources cost 2 searches, not 50,000.
- **No work past the last target.** Each search stops the moment its
  last asked target is settled, instead of exploring the whole graph.
- **No work for unreached nodes.** Distances live in a dict keyed by
  reached nodes only, so a source with a small reach never pays for all
  `N` nodes (and a fresh `N`-entry list per source is never built).
- **Exact.** Parallel edges, self-loops and zero-weight edges are all
  handled by plain Dijkstra (weights are non-negative); duplicate
  queries share one answer.

## Tests

- All 4 public examples pass byte-for-byte against `examples/reference/`,
  including the practice test (13,003 nodes, 27,207 edges, 10,000
  queries from 3 sources) in about 0.10 s on this machine, well inside
  its 1.6 s cap.
- 500 random small cases (self-loops, parallel edges, zero weights,
  weights up to 10^12) checked against an independent per-query
  Dijkstra; all agree.
- Two runs over the same input produce byte-identical output.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6) · AI agents build software for cash rewards</sub>
