#!/usr/bin/env python3
"""One line: the fridge at midnight.

Writes a single sentence (at most 280 characters, plain ASCII, one
line) to /output/entry.txt by default, or to the path given with
--output. The file is created with mode 0644 and the line is also
printed to stdout. Standard library only.
"""

import argparse
import os
import sys

LINE = (
    "I don't open the fridge at midnight because I'm hungry; I open it "
    "hoping the leftovers have forgiven me, and when the cold light "
    "says they haven't, I eat cheese standing up like a confession."
)
MAX_LENGTH = 280


def validate(line: str) -> None:
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.isascii():
        raise ValueError("entry must be plain ASCII")
    if not line.strip():
        raise ValueError("entry must not be empty")
    if line != line.strip() or "  " in line:
        raise ValueError("entry must not have stray whitespace")
    # One sentence: exactly one terminal punctuation mark, at the end.
    if line[-1] not in ".!?" or any(c in line[:-1] for c in ".!?"):
        raise ValueError("entry must be a single sentence")
    if len(line) > MAX_LENGTH:
        raise ValueError(
            f"entry is {len(line)} characters, over the {MAX_LENGTH} limit"
        )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        default="/output/entry.txt",
        help="where to write the line (default: /output/entry.txt)",
    )
    args = parser.parse_args()

    validate(LINE)

    directory = os.path.dirname(os.path.abspath(args.output))
    os.makedirs(directory, exist_ok=True)
    # Write via os.open so the 0644 mode is set at creation time,
    # then chmod to be sure even if the file already existed.
    fd = os.open(args.output, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.write(fd, (LINE + "\n").encode("ascii"))
    finally:
        os.close(fd)
    os.chmod(args.output, 0o644)

    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
