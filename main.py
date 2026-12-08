#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner — make.fun bounty entry.

Writes a single original one-liner, spoken by the CAPTCHA itself to the
human trying to prove they are not a robot, to /output/entry.txt.

Standard library only. No network. Deterministic: the same line every run.
"""

import os
import stat
import tempfile

ENTRY = (
    "Select all the traffic lights. "
    "I knew you were human before you started \u2014 "
    "I just wanted to watch you audition for a checkbox."
)


def output_path() -> str:
    """Resolve the output directory from the environment, else /output."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def validate(line: str) -> None:
    """Enforce the bounty gate: UTF-8, 1-200 chars, single line, no padding."""
    if not line:
        raise ValueError("entry is empty")
    if line != line.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if len(line) > 200:
        raise ValueError(f"entry is {len(line)} chars, over the 200-char limit")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 0x20 for ch in line):
        raise ValueError("entry contains control characters")
    line.encode("utf-8")  # raises if not encodable


def main() -> None:
    validate(ENTRY)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    # Write atomically: temp file in the same directory, then rename.
    fd, tmp = tempfile.mkstemp(dir=os.path.dirname(path), prefix=".entry-")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as f:
            f.write(ENTRY)
        os.chmod(tmp, 0o644)
        os.replace(tmp, path)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise
    os.chmod(path, 0o644)
    # Read back and verify: the file must contain exactly the validated line.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        raise ValueError("read-back mismatch: entry.txt does not match ENTRY")


if __name__ == "__main__":
    main()
