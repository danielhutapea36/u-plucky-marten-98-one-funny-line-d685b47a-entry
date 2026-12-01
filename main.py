#!/usr/bin/env python3
"""One Funny Line — make.fun entry (program/v1).

Writes exactly one short funny line to /output/entry.txt.

The line: a phone battery at 1% outlasts a relationship at 100%.
Setup in the first clause, payoff in the second — the nearly-dead phone
beats the full-strength relationship. No explanation of the joke.

Deterministic: the same line, byte for byte, on every run. Stdlib only.
"""

import hashlib
import os
import sys

LINE = "My phone lasted longer at 1% than my last relationship did at 100%."

# Gate (kit RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 200
# characters, not only white space.
MIN_CHARS = 1
MAX_CHARS = 200


def _check_length(line):
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            "line must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(line))
        )


def _check_shape(line):
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    if line != line.strip():
        raise ValueError("line must not have leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if "  " in line:
        raise ValueError("line must not contain double spaces")
    if any(ord(c) < 32 for c in line):
        raise ValueError("line must not contain control characters")
    if not any(c.isalpha() for c in line):
        raise ValueError("line must contain at least one letter")


def _check_bytes(line):
    if len(line.encode("utf-8")) > MAX_CHARS:
        raise ValueError("line must be at most %d UTF-8 bytes" % MAX_CHARS)


CHECKS = (_check_length, _check_shape, _check_bytes)


def validate(line):
    """Reject anything that would fail the gate or break the one-line form."""
    if not isinstance(line, str):
        raise ValueError("line must be text")
    for check in CHECKS:
        check(line)
    return True


def main():
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = LINE.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    # Read-back check: what landed on disk must be byte-identical to the line.
    with open(path, "rb") as f:
        read_back = f.read()
    if read_back != data:
        raise SystemExit("read-back mismatch: entry.txt differs from the line")
    if len(read_back) != len(data):
        raise SystemExit(
            "read-back mismatch: entry.txt is %d bytes, line is %d bytes"
            % (len(read_back), len(data))
        )
    # One sentence, one terminal period: the line must end with a single "."
    # and hold no other sentence-ending punctuation.
    if not LINE.endswith(".") or LINE.count(".") != 1:
        raise SystemExit("line must be exactly one sentence ending in '.'")
    if "!" in LINE or "?" in LINE:
        raise SystemExit("line must not contain '!' or '?'")
    print("wrote %s (%d chars, %d bytes)" % (path, len(LINE), len(data)))
    print("sha256: %s" % hashlib.sha256(data).hexdigest())
    return 0


if __name__ == "__main__":
    sys.exit(main())
