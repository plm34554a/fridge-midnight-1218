#!/usr/bin/env python3
"""One Line: The Fridge at Midnight.

Three beats in one sentence: a mundane midnight errand, the reversal
that the leftovers have organised an intervention, and the kicker that
the sole remaining loyalist is the expired yogurt -- the one item whose
judgement is itself past its sell-by date. The semicolon keeps it to a
single breath so the deadpan lands without a pause. This module
validates the sentence and writes it atomically to /output/entry.txt.
"""

import os
import sys
import tempfile

OUTPUT_PATH = "/output/entry.txt"
MAX_LENGTH = 280
ENDING_PUNCTUATION = (".", "!", "?")

LINE = (
    "I opened the fridge at midnight for water and interrupted my "
    "leftovers' intervention; only the expired yogurt still believed in me."
)


def validate(line: str) -> list[str]:
    """Return a list of problems with ``line``; empty means it is valid.

    A valid entry is a single sentence: non-empty, at most 280
    characters, free of line breaks, and closed by ending punctuation.
    """
    problems: list[str] = []
    if line != line.strip():
        problems.append("line must not have leading or trailing whitespace")
    if not line.strip():
        problems.append("line must not be empty")
    if len(line) > MAX_LENGTH:
        problems.append(f"line is {len(line)} chars, limit is {MAX_LENGTH}")
    if "\n" in line or "\r" in line:
        problems.append("line must not contain newlines")
    if line and not line.endswith(ENDING_PUNCTUATION):
        problems.append("line must end with '.', '!' or '?'")
    return problems


def write_entry(path: str, line: str) -> None:
    """Write ``line`` plus a newline to ``path`` atomically, mode 0644.

    The text goes to a temporary file in the same directory first, is
    flushed to disk, and is then moved over the target with os.replace,
    so a reader never sees a half-written entry.
    """
    directory = os.path.dirname(path) or "."
    os.makedirs(directory, exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(dir=directory, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(line + "\n")
            handle.flush()
            os.fsync(handle.fileno())
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, path)
    except BaseException:
        # Never leave the staging file behind on failure.
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


def main() -> int:
    problems = validate(LINE)
    if problems:
        for problem in problems:
            print(f"error: invalid entry line: {problem}", file=sys.stderr)
        return 1
    write_entry(OUTPUT_PATH, LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
