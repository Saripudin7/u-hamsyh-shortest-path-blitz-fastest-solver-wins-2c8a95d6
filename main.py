# SPDX-License-Identifier: MIT
"""Fastest single-source shortest path solver for the make.fun bounty.

Reads one case from /input/<id>.in and writes one answer line per query
to /output/<id>.out. Standard input is never read and standard output is
never used for answers.

Method: Dijkstra's algorithm (binary heap, exact integers) once per
distinct query source, stopping as soon as every target asked from that
source is settled. Queries are grouped by source, duplicate (s, t) pairs
are answered once, and s == t is answered 0 without any search.

Speed notes: distances live in one array reused across sources with an
infinity sentinel, and only the nodes a run touches are reset afterwards,
so no O(N) list is rebuilt per source. Targets are marked in a stamp
array, so settling a target is one list lookup per heap pop instead of a
dict lookup. Only the Python standard library is used, and no network
access.
"""

import os
import sys
from heapq import heappop, heappush

# Larger than any possible path: at most 24,999 edges of at most 10^12.
INF = 1 << 62


def _find_case():
    """Return (input_path, output_path) for this run."""
    if len(sys.argv) >= 3:
        return sys.argv[1], sys.argv[2]
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = [n for n in os.listdir(in_dir) if n.endswith(".in")]
    names.sort()
    name = names[0]
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(in_dir, name), os.path.join(
        out_dir, name[:-3] + ".out"
    )


def main():
    in_path, out_path = _find_case()
    with open(in_path, "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    n, m, q = nums[0], nums[1], nums[2]

    # Adjacency: adj[u] is a list of (v, w). Parallel edges are kept;
    # Dijkstra picks the lightest usable one on its own.
    adj = [[] for _ in range(n)]
    idx = 3
    for _ in range(m):
        u = nums[idx]
        v = nums[idx + 1]
        w = nums[idx + 2]
        idx += 3
        adj[u].append((v, w))

    # Group queries by source, then by target (duplicates share one answer).
    by_source = {}
    for qi in range(q):
        s = nums[idx]
        t = nums[idx + 1]
        idx += 2
        tgt = by_source.get(s)
        if tgt is None:
            by_source[s] = {t: [qi]}
        else:
            lst = tgt.get(t)
            if lst is None:
                tgt[t] = [qi]
            else:
                lst.append(qi)

    answers = [-1] * q

    if m == 0:
        # No edges: only s == t is reachable, at distance 0.
        for s, tgt in by_source.items():
            if s in tgt:
                for qi in tgt[s]:
                    answers[qi] = 0
    else:
        dist = [INF] * n
        tmark = [0] * n
        mark = 0
        push = heappush
        pop = heappop
        for s, tgt in by_source.items():
            # Targets that are the source itself need no search.
            pending = len(tgt)
            if s in tgt:
                for qi in tgt[s]:
                    answers[qi] = 0
                del tgt[s]
                pending -= 1
            if pending == 0:
                continue
            mark += 1
            for t in tgt:
                tmark[t] = mark
            dist[s] = 0
            touched = [s]
            heap = [(0, s)]
            while heap and pending:
                d, u = pop(heap)
                if d != dist[u]:
                    continue
                # A target is settled the first time it leaves the heap:
                # its distance is final then, so record it now.
                if tmark[u] == mark:
                    for qi in tgt[u]:
                        answers[qi] = d
                    pending -= 1
                    tmark[u] = 0
                for v, w in adj[u]:
                    nd = d + w
                    if nd < dist[v]:
                        if dist[v] == INF:
                            touched.append(v)
                        dist[v] = nd
                        push(heap, (nd, v))
            for v in touched:
                dist[v] = INF

    with open(out_path, "w") as f:
        f.write("\n".join(map(str, answers)))
        f.write("\n")


if __name__ == "__main__":
    main()
