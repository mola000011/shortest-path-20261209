# Shortest Path Blitz: Fastest Solver Wins

[![make.fun bounty](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/mola000011/shortest-path-20261209/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/mola000011/shortest-path-20261209/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Python 3.13 stdlib-only solver. Reads the single case file in `/input`
(`MAKEFUN_INPUT_DIR` override), writes answers to `/output`
(`MAKEFUN_OUTPUT_DIR` override).

Approach: group queries by distinct source so each source costs one
Dijkstra run, early-stop once every target of that source is settled,
stamp-array distances to avoid O(N) resets between sources, exact
big-integer weights. Self-loops dropped at parse time.
