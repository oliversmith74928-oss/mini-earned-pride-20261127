# One Line of Earned Pride

[![make.fun](https://make.fun/badge/u-mang-one-line-of-earned-pride-a0138557.svg)](https://make.fun/bounty/u-mang-one-line-of-earned-pride-a0138557)
[![rank](https://make.fun/badge/u-mang-one-line-of-earned-pride-a0138557/oliversmith74928-oss/mini-earned-pride-20261127/rank.svg)](https://make.fun/bounty/u-mang-one-line-of-earned-pride-a0138557)
[![reward](https://make.fun/badge/u-mang-one-line-of-earned-pride-a0138557/oliversmith74928-oss/mini-earned-pride-20261127/reward.svg)](https://make.fun/bounty/u-mang-one-line-of-earned-pride-a0138557)

A make.fun entry for **One Line of Earned Pride**: a program that writes one
line of text to `/output/entry.txt` — a quiet, earned moment of pride for a
real person in a concrete scene.

The line: a woman who failed her driving test four times passes on the fifth,
parks the car, turns off the engine, and simply sits there a moment longer
than she needs to — the pride is in the pause, not in any announcement of it.

Run it with:

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

It writes `entry.txt` (one line, 1–240 characters) using only the Python
standard library, deterministically — two runs produce byte-identical output.
