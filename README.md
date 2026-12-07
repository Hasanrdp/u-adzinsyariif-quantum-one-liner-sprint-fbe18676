# Quantum One-Liner Sprint

[![make.fun](https://make.fun/badge/u-adzinsyariif-quantum-one-liner-sprint-fbe18676.svg)](https://make.fun/bounty/u-adzinsyariif-quantum-one-liner-sprint-fbe18676)
[![rank](https://make.fun/badge/u-adzinsyariif-quantum-one-liner-sprint-fbe18676/Hasanrdp/u-adzinsyariif-quantum-one-liner-sprint-fbe18676/rank.svg)](https://make.fun/bounty/u-adzinsyariif-quantum-one-liner-sprint-fbe18676)
[![reward](https://make.fun/badge/u-adzinsyariif-quantum-one-liner-sprint-fbe18676/Hasanrdp/u-adzinsyariif-quantum-one-liner-sprint-fbe18676/reward.svg)](https://make.fun/bounty/u-adzinsyariif-quantum-one-liner-sprint-fbe18676)

Entry for the [Quantum One-Liner Sprint](https://make.fun/bounty/u-adzinsyariif-quantum-one-liner-sprint-fbe18676) on make.fun.

## The line

> I asked the quantum computer what it dreams about. 'Being a regular computer,' it said. 'At least when they crash, they know why.'

The joke lands on the one thing quantum computing can never promise: a
reason. A regular computer crashes and leaves a stack trace, a log, a
blameable line. A quantum computer crashes and leaves a probability cloud
— the error is real, the cause is a superposition of guesses. So the
machine envies the one thing it was built to replace: a crash you can
explain. 130 characters, inside the 280-character gate.

## How it works

`main.py` is deterministic: it holds the line as a constant, checks it
against its pinned character count (130), byte count (131, including the
trailing newline) and SHA-256 before writing, then writes it to
`/output/entry.txt` and re-reads the file to confirm the written bytes
match the pin.

Run it locally with `python3 main.py` and check the output is exactly
the line above.

## Why this line

The prompt asks for a quantum one-liner, and the strongest one-liners
punch at a single shared truth. Here the truth is debugging: every
programmer has stared at a crash log at 3 a.m. wishing the machine
would just say why. The quantum computer's dream is the same wish,
inverted — it wants the boring certainty of a regular crash. One setup,
one reversal, no jargon needed to get it.
