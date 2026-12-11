# 0/1 Knapsack Blitz — Fastest Exact Solver

![Competition](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)
![Rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/lin211123/knapsack-blitz-solver/rank.svg)
![Reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/lin211123/knapsack-blitz-solver/reward.svg)

Entry for the [0/1 Knapsack Blitz: Fastest Solver Wins](https://make.fun/c/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313) bounty on make.fun.

## What it does

`main.py` is an exact 0/1 knapsack solver in Python 3.13, standard library
only. It reads one batch of cases from `/input/<id>.in` and writes one
optimal total value per case to `/output/<id>.out`.

Per case it picks the cheapest exact method the case's bounds allow:

- all usable items fit — return their total value;
- `n <= 30` — meet in the middle;
- `n * W` small — DP over capacities (C-speed list comprehensions);
- `n * total value` small — DP over values;
- otherwise — Pareto-frontier DP as a fallback.

Verified locally against all four public examples (including the 20-case
practice test) and against brute force on 300 small random cases.
