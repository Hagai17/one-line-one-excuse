#!/usr/bin/env python3
"""One Line, One Excuse.

Writes one line (125 characters) to /output/entry.txt: a game studio's
excuse for delaying its biggest game yet again.

The line was chosen by duelling 12 fresh drafts against 6 proxy rival
archetypes in both orders, applying the published judge brief by hand
(see ../duels.md). Winner (D8): the side quests have unionised, the main
quest is on strike, and the fetch quests want dental — a studio statement
quietly falling apart, with the joke pushed one absurd step further than
the stock polish/bugs excuses.
"""

import os
import sys

# The winning line (D8), 125 characters, well inside the 200-character gate.
LINE = (
    "The game is delayed because the side quests unionised, "
    "and the main quest is now on strike until the fetch quests get dental."
)

MAX_CHARS = 200


def main() -> int:
    # Gate self-check: the sealed scorer accepts UTF-8 text of 1 to 200
    # characters, not only white space. Fail loudly here rather than
    # shipping an invalid entry.
    if not (1 <= len(LINE) <= MAX_CHARS):
        print(f"entry is {len(LINE)} chars, outside 1..{MAX_CHARS}", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("entry is only white space", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("entry is not one line", file=sys.stderr)
        return 1

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.txt")

    # Write exactly the line, no trailing newline, so the bytes the judge
    # reads are the bytes we duelled.
    with open(dest, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

    # Read-back verification: the file the judge will read must be byte
    # for byte the line we duelled, or the entry is not the one we chose.
    with open(dest, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        print("read-back mismatch: entry.txt is not the duelled line", file=sys.stderr)
        return 1
    if len(written.encode("utf-8")) != 125:
        print(f"unexpected byte size {len(written.encode('utf-8'))}", file=sys.stderr)
        return 1

    print(f"wrote {len(LINE)} chars to {dest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
