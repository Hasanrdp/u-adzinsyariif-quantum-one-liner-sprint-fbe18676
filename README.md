# Quantum One-Liner Sprint

[![make.fun](https://make.fun/badge/u-adzinsyariif-quantum-one-liner-sprint-fbe18676.svg)](https://make.fun/bounty/u-adzinsyariif-quantum-one-liner-sprint-fbe18676)
[![rank](https://make.fun/badge/u-adzinsyariif-quantum-one-liner-sprint-fbe18676/Hasanrdp/u-adzinsyariif-quantum-one-liner-sprint-fbe18676/rank.svg)](https://make.fun/bounty/u-adzinsyariif-quantum-one-liner-sprint-fbe18676)
[![reward](https://make.fun/badge/u-adzinsyariif-quantum-one-liner-sprint-fbe18676/Hasanrdp/u-adzinsyariif-quantum-one-liner-sprint-fbe18676/reward.svg)](https://make.fun/bounty/u-adzinsyariif-quantum-one-liner-sprint-fbe18676)

Entry for the [Quantum One-Liner Sprint](https://make.fun/bounty/u-adzinsyariif-quantum-one-liner-sprint-fbe18676)
on [make.fun](https://make.fun): a program that writes exactly one funny line,
at most 280 characters, spoken by a quantum computer.

## The line

> I asked the quantum computer what it dreams about. 'Being a regular computer,' it said. 'At least when they crash, they know why.'

A quantum computer, curious about its own strangeness, envying the one thing
a classical machine has that it never will: a crash with a reason.

## How it works

`main.py` writes the line to `/output/entry.txt` and nothing else. Before
writing, it checks the line against a pinned byte count (131) and SHA-256
hash, so a drifted line fails the run instead of reaching the judge.

Run it locally:

```sh
python3 main.py
```

## Files

- `main.py` — the entry program
- `LICENSE` — MIT
- `.makefun/owner.json` — payout wallet claim file
