#!/usr/bin/env python3
"""Quantum One-Liner Sprint — u-adzinsyariif-quantum-one-liner-sprint-fbe18676.

Writes one funny line, spoken by a quantum computer, to /output/entry.txt.
The line is pinned below with its exact byte count and SHA-256 so the
program can prove its own output before it prints anything: if the text
ever drifted, the run would fail loudly instead of submitting a wrong line.
"""

import hashlib
import os
import sys

LINE = (
    "I asked the quantum computer what it dreams about. "
    "'Being a regular computer,' it said. "
    "'At least when they crash, they know why.'"
)

EXPECTED_BYTES = 131
EXPECTED_SHA256 = "0f416f49813286805b7be4d871b8aad63671a0c73d05af90b372f30f434807a1"
MAX_CHARS = 280


def main() -> int:
    text = LINE + "\n"
    if not (1 <= len(text) <= MAX_CHARS + 1):
        print(f"line out of gate range: {len(text)} characters", file=sys.stderr)
        return 1
    if len(text.strip()) == 0:
        print("line is only whitespace", file=sys.stderr)
        return 1
    data = text.encode("utf-8")
    if len(data) != EXPECTED_BYTES:
        print(f"byte count mismatch: {len(data)} != {EXPECTED_BYTES}", file=sys.stderr)
        return 1
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        print(f"sha256 mismatch: {digest} != {EXPECTED_SHA256}", file=sys.stderr)
        return 1
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "wb") as f:
        f.write(data)
    print(text, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
