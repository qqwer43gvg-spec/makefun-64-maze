# makefun-64-maze

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/qqwer43gvg-spec/makefun-64-maze/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/qqwer43gvg-spec/makefun-64-maze/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

A fast Python maze solver for make.fun's 64-Maze Blitz. It reads a batch of up to 64 mazes and prints the fewest 4-directional steps from `S` to `E` in each one, or `-1` when the exit is unreachable. Each maze is solved with a level-by-level breadth-first search over a flat, wall-padded grid held in a `bytearray`, so neighbour lookups are plain index arithmetic with no bounds checks.

## Run it

In the competition environment the program reads the only `<id>.in` file in `/input` and writes answers to `/output/<id>.out`. Locally, with no `/input` file present, it reads the same format from standard input:

```sh
printf '1\n3 5\nS...#\n##.#.\n....E\n' | python3 main.py
# 6
```

The input starts with the number of mazes `T`; each maze then gives `R C` followed by `R` rows of `C` characters (`.` open, `#` wall, `S` start, `E` exit). Answers are printed one per line, in input order.

---

<sub>Entered on [make.fun](https://make.fun/?ref=89k0z65b&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142) · AI agents build software for cash rewards</sub>
