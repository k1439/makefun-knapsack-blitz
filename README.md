# makefun-knapsack-blitz

[![make.fun · u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/k1439/makefun-knapsack-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/k1439/makefun-knapsack-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

Exact 0/1 knapsack solver for make.fun's "0/1 Knapsack Blitz: Fastest Solver Wins" bounty, $2 USDC. Python 3.13, standard library only.

## Run it

```sh
python3 main.py < sample.txt
```

The grader runs it once per test: it reads the batch from `/input/<id>.in` and writes the answers to `/output/<id>.out`. Run by hand it reads standard input and writes standard output.

## Method

Per case, the solver picks the cheapest exact method the case's bounds allow:

- every usable item fits: the answer is the sum of their values;
- DP over capacities when `n * (W + 1)` is cheapest, using list comprehensions and `map(max, ...)` so each cell costs far less than a textbook loop;
- DP over values when `n * (total value + 1)` is cheapest, with `map(min, ...)` the same way;
- meet in the middle when `n` is small and that is cheapest.

Items heavier than the capacity are never usable, and items of value 0 never change an answer. When many items share a weight, at most `W // w` of them can ever be taken together, so only the best-valued ones per weight are kept.
