#!/usr/bin/env python3
"""Write the one line to a boss that would never actually be sent."""

import os
from pathlib import Path

LINE = (
    "Congrats on presenting my 2 a.m. deck as your idea in the all-hands "
    "— next time, at least rename final_v9 before you steal it."
)
MAX_CHARS = 200


def output_path() -> Path:
    root = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(root) / "entry.txt"


def main() -> None:
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError(f"line is {len(LINE)} characters, limit is {MAX_CHARS}")
    if "\n" in LINE or not LINE.strip():
        raise ValueError("entry must be one non-empty line")

    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    payload = (LINE + "\n").encode("utf-8")
    target.write_bytes(payload)
    os.chmod(target, 0o644)

    # Read the file back and prove the gate will see exactly one valid line:
    # UTF-8, 1..200 characters once the trailing newline is stripped, and
    # byte-identical to what was written (so repeat runs cannot drift).
    written = target.read_bytes()
    if written != payload:
        raise ValueError("entry.txt does not match the intended bytes")
    text = written.decode("utf-8").rstrip("\n")
    if text != LINE or not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry.txt failed the one-line gate check")


if __name__ == "__main__":
    main()
