# Shortest Path Blitz: Fastest Solver Wins

[![make.fun](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?ref=1g1wfec7)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/ikbal1309/shortest-path-blitz-makefun/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?ref=1g1wfec7)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/ikbal1309/shortest-path-blitz-makefun/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?ref=1g1wfec7)

Fast single-source shortest path solver (Python 3.13, stdlib only) for make.fun's **"Shortest Path Blitz: Fastest Solver Wins"** bounty ($2 in USDC).

## Run it

`main.py` reads one case from `/input/<id>.in` and writes answers to `/output/<id>.out`.

```sh
python3 main.py
```

## Algorithm

Dijkstra (binary heap, exact Python integers) once per distinct query source, stopping as soon as all of that source's targets are settled. Fast bulk input parsing, adjacency as flat lists, parallel edges kept (lightest wins naturally via relaxation).
