# advent-code-2026

This repository contains my solutions for the [Advent of Code 2026](https://adventofcode.com/2026) challenge. The programming language used is Python.

Advent of Code is an annual series of small programming puzzles for a variety of skill sets and skill levels that can be solved in any programming language you like.

Each day of the challenge features two-part puzzles, and this repo will hold the code I write to solve them.

## Running

Run a specific day:

```bash
advent-code-2026 NN
```

Or:

```bash
python -m advent_code_2026 NN
```

Replace `NN` with the day number (e.g. `1`). Both parts are printed.

> [!WARNING]
> The input for each day is not committed, as sharing parts of Advent of Code in repositories like this one is discouraged.

## Folder structure

```
advent-code-2026/
├── docs/                 # documentation
├── src/
│   └── advent_code_2026/ # installable Python package
│       ├── __main__.py   # python -m advent_code_2026
│       ├── cli.py        # advent-code-2026 <day> command
│       ├── utils.py      # shared helpers (read_input, timer, submit)
│       ├── solutions/
│       │   ├── base.py   # abstract Solution base class
│       │   ├── template/ # copy this folder to dayNN/ to start a new day
│       │   └── dayNN/    # one folder per day you solve
│       └── ...
├── pyproject.toml        # project metadata + console script entry point
└── README.md
```

## Day ownership

Each day folder is self-contained: its own `solution.py` and `input.txt`. Days do not depend on each other.