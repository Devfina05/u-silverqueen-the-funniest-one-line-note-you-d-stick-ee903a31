#!/usr/bin/env python3
"""Coffee's On, Bedhead and All.

A one-line bathroom-mirror note for make.fun: warm, specific, and
readable at a glance while someone is still half asleep.
"""

import os
import sys
from pathlib import Path

TITLE = "Coffee's On, Bedhead and All"

# The note itself: coffee for care, keys for the practical save, and
# bedhead for the affectionate joke that makes it feel personal.
LINE = (
    "Good morning, love — coffee's on, your keys are by the door, "
    "and that bedhead is honestly working for you."
)

MIN_CHARS = 1
MAX_CHARS = 140


def validate(line: str) -> str:
    """Return the line if it passes the gate, else raise ValueError."""
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(line)}"
        )
    # Round-trip through UTF-8 so an unencodable character fails here,
    # not in the grader.
    line.encode("utf-8").decode("utf-8")
    return line


def output_path() -> Path:
    """Where entry.txt goes: MAKEFUN_OUTPUT_DIR if set, else /output."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(out_dir) / "entry.txt"


def write_entry(line: str = LINE) -> Path:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(validate(line), encoding="utf-8")
    return path


def verify(path: Path | None = None) -> bool:
    """Re-read the written entry and check it against the gate."""
    target = path if path is not None else output_path()
    text = target.read_text(encoding="utf-8")
    validate(text)
    if text != LINE:
        raise ValueError("written entry does not match the intended line")
    return True


def main(argv: list[str]) -> int:
    if argv and argv != ["--verify"]:
        print("usage: main.py [--verify]", file=sys.stderr)
        return 2
    path = write_entry()
    if argv == ["--verify"]:
        verify(path)
        print(f"verify ok: {len(LINE)} characters, UTF-8, single line")
    print(LINE)
    print(f"wrote {len(LINE)} characters to {path}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
