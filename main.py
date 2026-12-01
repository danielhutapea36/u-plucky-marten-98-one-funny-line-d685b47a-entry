#!/usr/bin/env python3
"""One Funny Line — make.fun entry (program/v1).

Writes exactly one short funny line to /output/entry.txt.

The line: a voicemail greeting promises a callback; the joke is that the
promise is a lie the speaker recorded once and now has to live with.
Setup in the first half, payoff in the second, no explanation of the joke.

Deterministic: the same line, byte for byte, on every run. Stdlib only.
"""

import hashlib
import os
import sys

LINE = "My voicemail says I'll call you back — a lie I recorded once and now have to live with."

# Gate (kit RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 200
# characters, not only white space.
MIN_CHARS = 1
MAX_CHARS = 200


def validate(line):
    """Reject anything that would fail the gate or break the one-line form."""
    if not isinstance(line, str):
        raise ValueError("line must be text")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            "line must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(line))
        )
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
    return True


def main():
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = LINE.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    # Read-back check: what landed on disk must be byte-identical to the line,
    # and its byte length must equal the line's UTF-8 byte length.
    with open(path, "rb") as f:
        read_back = f.read()
    if read_back != data:
        raise SystemExit("read-back mismatch: entry.txt differs from the line")
    if len(read_back) != len(data):
        raise SystemExit(
            "read-back mismatch: entry.txt is %d bytes, line is %d bytes"
            % (len(read_back), len(data))
        )
    print("wrote %s (%d chars, %d bytes)" % (path, len(LINE), len(data)))
    print("sha256: %s" % hashlib.sha256(data).hexdigest())
    return 0


if __name__ == "__main__":
    sys.exit(main())
