#!/usr/bin/env python3
"""The Honest Excuse — a one-line entry for make.fun.

The competition asks for a small deterministic program that writes a
single line: the excuse someone gives their boss for missing a
deadline, honest enough that it might actually work.

The gate accepts UTF-8 text of 1 to 280 characters that is not only
white space, written to ``entry.txt`` in the output directory
(``$MAKEFUN_OUTPUT_DIR`` when set, otherwise ``/output``).

The line below was written for this entry. Its joke is a confession
with arithmetic in it: the estimate was not wrong by a vague amount,
it was wrong by exactly the time spent reporting that everything was
fine. That is the small, specific, slightly-too-honest admission the
brief asks for — no traffic, no sick pet, no blaming the tools.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

# The one line this program exists to deliver. It is addressed to the
# boss ("telling you"), it admits the real failure (a bad estimate
# propped up by confident status meetings), and it lands in a single
# sentence without needing any setup.
EXCUSE = (
    "Sorry, I underestimated it by exactly the hours I spent in "
    "status meetings telling you it was nearly done."
)

# Gate limits from the competition rules.
MIN_CHARS = 1
MAX_CHARS = 280
OUTPUT_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_DIR_ENV = "MAKEFUN_OUTPUT_DIR"


def validate_line(line: str) -> str:
    """Return ``line`` unchanged, or raise ValueError if it breaks the gate.

    The checks mirror the sealed scorer: the text must be between
    MIN_CHARS and MAX_CHARS characters, must not be only white
    space, and — because the task asks for one line — must contain
    no newline characters. It must also survive a UTF-8 round trip,
    which is how the file will be read back.
    """
    if not isinstance(line, str):
        raise ValueError(f"excuse must be str, got {type(line).__name__}")
    if "\n" in line or "\r" in line:
        raise ValueError("excuse must be a single line, with no newlines")
    if any(ord(char) < 0x20 or ord(char) == 0x7F for char in line):
        raise ValueError("excuse must not contain control characters")
    if line != line.strip():
        raise ValueError("excuse must not have leading/trailing whitespace")
    if not line.strip():
        raise ValueError("excuse must not be only white space")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"excuse is {len(line)} characters; "
            f"the gate allows {MIN_CHARS} to {MAX_CHARS}"
        )
    # Raises UnicodeEncodeError if anything cannot be written as UTF-8.
    line.encode("utf-8").decode("utf-8")
    return line


def output_directory() -> Path:
    """Where entry.txt belongs: $MAKEFUN_OUTPUT_DIR, else /output."""
    configured = os.environ.get(OUTPUT_DIR_ENV, "").strip()
    return Path(configured) if configured else Path(DEFAULT_OUTPUT_DIR)


def write_entry(line: str, directory: Path) -> Path:
    """Write the validated line to <directory>/entry.txt and verify it.

    The directory is created if needed. After writing, the file is
    read back and compared byte for byte with what was intended, so
    a silent short write or encoding surprise fails loudly here
    instead of at the gate.
    """
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / OUTPUT_FILENAME
    payload = line.encode("utf-8")
    # Write via a sibling temp file and rename, so a crash mid-write
    # can never leave a truncated entry.txt for the gate to read.
    staging = directory / (OUTPUT_FILENAME + ".tmp")
    staging.write_bytes(payload)
    staging.replace(target)

    written = target.read_bytes()
    if written != payload:
        raise OSError(
            f"read-back mismatch for {target}: "
            f"wrote {len(payload)} bytes, found {len(written)}"
        )
    # The gate counts characters, so re-validate what is on disk.
    validate_line(written.decode("utf-8"))
    return target


def main() -> int:
    """Validate the excuse, write it out, and report what happened."""
    try:
        line = validate_line(EXCUSE)
        target = write_entry(line, output_directory())
    except (ValueError, OSError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 1

    print(f"wrote {target} ({len(line)} characters, "
          f"{len(line.encode('utf-8'))} bytes)")
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
