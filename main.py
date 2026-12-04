#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off — entry writer (stdlib only)."""

import os
import sys

EXCUSE_LINE = (
    "Sorry \u2014 I spent the whole token budget politely refactoring "
    "the deadline into a TODO, then confidently shipped the refactor "
    "and deleted the deadline itself."
)


def pick_entry_path():
    """Resolve where entry.txt goes, in grader order."""
    entry_out = os.environ.get("ENTRY_OUT")
    if entry_out:
        if os.path.isdir(entry_out):
            return os.path.join(entry_out, "entry.txt")
        return entry_out
    makefun_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if makefun_dir:
        return os.path.join(makefun_dir, "entry.txt")
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def validate_excuse(line):
    """Gate: 1-200 chars, <=30 words, one sentence, non-blank UTF-8."""
    if not line or not line.strip():
        raise SystemExit("entry is empty or whitespace-only")
    if len(line) > 200:
        raise SystemExit("entry exceeds 200 characters")
    if len(line.split()) > 30:
        raise SystemExit("entry exceeds 30 words")
    if line.count(".") > 1 or "!" in line or "?" in line:
        raise SystemExit("entry must be a single sentence")
    line.encode("utf-8")


def write_entry(line, dest):
    """Write the excuse to dest with no trailing newline."""
    parent = os.path.dirname(dest)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(dest, "w", encoding="utf-8", newline="") as fh:
        fh.write(line)


def main():
    validate_excuse(EXCUSE_LINE)
    dest = pick_entry_path()
    write_entry(EXCUSE_LINE, dest)
    sys.stdout.write(EXCUSE_LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
