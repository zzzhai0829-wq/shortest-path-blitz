#!/usr/bin/env python3
"""Fastest single-source shortest path solver.

Reads one case from /input/<id>.in and writes its answers to
/output/<id>.out. The grader mounts exactly one case per run; standard
input is closed there, so nothing is read from stdin and nothing is
printed. When /input does not exist (local runs) the program reads stdin
and writes stdout instead, which keeps local testing simple.

Input format: first line N M Q, then M lines "u v w" (a directed edge
from u to v of weight w), then Q lines "s t" (one query each). Nodes are
numbered 0 to N-1, weights are non-negative integers up to 10^12.

Output: Q lines, one per query in input order, the least total weight of
a directed path from s to t, or -1 when t cannot be reached from s.
s == t answers 0. Answers are exact integers (they can pass 2**53), so
all arithmetic is integer arithmetic -- no floats anywhere, not even as
a sentinel (the "infinity" below is a plain int larger than any path).

Method: Dijkstra with a binary heap (heapq), once per distinct source
among the queries, stopping as soon as every target asked from that
source is settled. Distances live in a dict keyed by reached nodes only,
so a source whose reach is small pays only for its reach, never for all
N nodes. Parallel edges, self-loops and zero-weight edges are all handled
by plain Dijkstra (weights are non-negative). Only the Python standard
library is used. The program is deterministic: the same input always
produces byte-identical output.
"""

import os
from heapq import heappop, heappush

# Larger than any possible path weight (max path: 24,999 edges of 10^12,
# plus slack); used only as a "not yet reached" sentinel, never output.
INF = 10 ** 30


def solve(data):
    """Solve one case given as an iterable of ints; return the answer text."""
    it = iter(data)
    n = next(it)
    m = next(it)
    q = next(it)

    adj = [[] for _ in range(n)]
    for _ in range(m):
        u = next(it)
        v = next(it)
        w = next(it)
        adj[u].append((v, w))

    # Group the queries by source; remember each query's position.
    by_source = {}
    for i in range(q):
        s = next(it)
        t = next(it)
        by_source.setdefault(s, []).append((i, t))

    answers = [-1] * q

    for s, queries in by_source.items():
        # Distinct targets asked from this source, with their query indices.
        targets = {}
        for i, t in queries:
            if t == s:
                answers[i] = 0
            else:
                targets.setdefault(t, []).append(i)
        pending = len(targets)
        if pending == 0:
            continue

        dist = {s: 0}
        heap = [(0, s)]
        get = dist.get
        target_get = targets.get
        while heap and pending:
            du, u = heappop(heap)
            if du != get(u):
                continue  # stale heap entry
            hit = target_get(u)
            if hit is not None:
                for i in hit:
                    answers[i] = du
                pending -= 1
                if pending == 0:
                    break
            for v, w in adj[u]:
                nd = du + w
                if nd < get(v, INF):
                    dist[v] = nd
                    heappush(heap, (nd, v))

    return "\n".join(str(a) for a in answers) + "\n"


def main():
    try:
        names = os.listdir("/input")
    except OSError:
        names = []
    if names:
        case_id = names[0]
        in_path = "/input/" + case_id
        with open(in_path, "rb") as f:
            data = f.read()
        text = solve(map(int, data.split()))
        out_name = case_id[:-3] + ".out" if case_id.endswith(".in") else case_id + ".out"
        try:
            with open("/output/" + out_name, "w") as f:
                f.write(text)
        except OSError:
            # The grader's /output is writable; this fallback is only for
            # local runs where it is not mounted.
            with open(out_name, "w") as f:
                f.write(text)
    else:
        import sys

        text = solve(map(int, sys.stdin.buffer.read().split()))
        sys.stdout.write(text)


if __name__ == "__main__":
    main()
