#!/usr/bin/env python3
"""Quantum One-Liner Sprint — entry program.

Writes one quantum-computer joke to /output/entry.txt: a single line
about what a quantum computer dreams about. The text is fixed and
deterministic. The program verifies its own output against the pinned
character count, byte count and SHA-256 before writing it, so a changed
line can never slip through silently.

The file is written WITH a trailing newline, so the output is exactly
131 bytes: 130 characters of text plus 1 newline byte.
"""

import hashlib
import os
import sys

ENTRY = "I asked the quantum computer what it dreams about. 'Being a regular computer,' it said. 'At least when they crash, they know why.'"

EXPECTED_CHARS = 130
EXPECTED_BYTES = 131
EXPECTED_SHA256 = "0f416f49813286805b7be4d871b8aad63671a0c73d05af90b372f30f434807a1"


def main() -> int:
    if not ENTRY.strip():
        print("entry is blank", file=sys.stderr)
        return 1
    if not 1 <= len(ENTRY) <= 280:
        print(f"entry is {len(ENTRY)} chars, gate needs 1-280", file=sys.stderr)
        return 1
    if "\n" in ENTRY:
        print("entry must be a single line", file=sys.stderr)
        return 1
    try:
        ENTRY.encode("utf-8")
    except UnicodeEncodeError:
        print("entry is not valid UTF-8", file=sys.stderr)
        return 1
    if len(ENTRY) != EXPECTED_CHARS:
        print(f"entry is {len(ENTRY)} chars, expected {EXPECTED_CHARS}", file=sys.stderr)
        return 1
    data = (ENTRY + "\n").encode("utf-8")
    if len(data) != EXPECTED_BYTES:
        print(f"output is {len(data)} bytes, expected {EXPECTED_BYTES}", file=sys.stderr)
        return 1
    if hashlib.sha256(data).hexdigest() != EXPECTED_SHA256:
        print("output hash mismatch", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "wb") as f:
        f.write(data)
    written = open(os.path.join(out_dir, "entry.txt"), "rb").read()
    if written != data:
        print("written bytes do not match the pin", file=sys.stderr)
        return 1
    print(ENTRY)
    print(f"[ok] wrote {os.path.join(out_dir, 'entry.txt')}: "
          f"{len(ENTRY)} chars, {len(data)} bytes, "
          f"sha256 {hashlib.sha256(data).hexdigest()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

# Verification notes (kept with the program so the pin is checkable by hand):
# - Entry: 130 characters, one line, plain ASCII, valid UTF-8.
# - Output: the entry plus one trailing newline = 131 bytes.
# - Pinned SHA-256 of those 131 bytes:
#   0f416f49813286805b7be4d871b8aad63671a0c73d05af90b372f30f434807a1
# - Run: python3 main.py  (writes $MAKEFUN_OUTPUT_DIR/entry.txt, default /output/entry.txt)
# - The program re-reads the file it just wrote and refuses to report
#   success unless the written bytes match the pin exactly.

