"""One Line, 2027: The Bold Bitcoin and AI Call — entry program.

One original one-line prediction, at most 180 characters. By 31
December 2027 Bitcoin closes above $250,000, an AI agent files its
first tax return, and the human who trained it is the first one it
replaces, logged as efficiency. The program writes exactly that line
to /output/entry.txt. Pass a path as the first argument to write
somewhere else instead, which is handy for a local dry run.
"""

import sys
from pathlib import Path

ENTRY_LINE = (
    "By 31 December 2027 Bitcoin closes above $250,000, an AI agent "
    "files its first tax return, and the human who trained it is the "
    "first one it replaces, logged as efficiency."
)

OUTPUT_PATH = Path("/output/entry.txt")

# 171 characters, inside the 1-180 character gate. The line is a dated,
# checkable call on both halves of the brief, and the twist is the
# bookkeeping: the replacement is filed away as efficiency, in the
# agent's own words rather than the human's.


def build_entry() -> str:
    """Return the entry line, enforcing the character gate."""
    line = ENTRY_LINE
    if not 1 <= len(line) <= 180:
        raise ValueError(f"entry is {len(line)} chars, gate allows 1-180")
    if not line.strip() or "\n" in line:
        raise ValueError("entry must be a single non-blank line")
    return line


def main(argv: list[str]) -> None:
    line = build_entry()
    target = Path(argv[1]) if len(argv) > 1 else OUTPUT_PATH
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(line + "\n", encoding="utf-8")
    written = target.read_text(encoding="utf-8")
    if written != line + "\n":
        raise ValueError("round-trip check failed")
    if len(written.rstrip("\n")) != len(line):
        raise ValueError("written length differs from entry length")
    print(f"wrote {target} ({len(line)} chars)")


if __name__ == "__main__":
    main(sys.argv)
