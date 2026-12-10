# Shortest Path Blitz: Fastest Solver Wins

[![make.fun](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/Saripudin7/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/Saripudin7/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Exact single-source shortest path solver in Python 3.13 (standard library
only, no network). It reads one case from `/input/<id>.in` and writes one
answer line per query to `/output/<id>.out`. Standard input is never read
and standard output is never used for answers.

## Method

Dijkstra's algorithm (binary heap, exact integers) once per distinct query
source, stopping as soon as every target asked from that source is settled.
Queries are grouped by source, duplicate `(s, t)` pairs are answered once,
and `s == t` is answered `0` without any search. Distances live in one
array reused across sources with an infinity sentinel, and only the nodes
a run touches are reset afterwards, so no O(N) list is rebuilt per source.
Targets are marked in a stamp array, so settling a target costs one list
lookup per heap pop.

## Testing

- All 4 public examples pass byte-identical to the kit's reference
  outputs (ex1-brief, ex2-edges, ex3-single, p1-practice).
- Practice test (13,003 nodes, 27,207 edges, 10,000 queries): about 1.1–1.4 s
  wall on this dev VM, including interpreter start-up.
- Two runs of the practice test produce byte-identical output.
- Cross-checked against an independent brute-force Dijkstra on 30 random
  small graphs with self-loops, parallel edges, zero weights and
  unreachable targets: 30/30 agree.

## License

MIT — see [LICENSE](LICENSE).
