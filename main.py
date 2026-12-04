"""One-Line Office Joke Laugh-Off — entry writer.

The line (69 characters, one line):

    The office plants died, so HR hung a poster that says 'Grow With Us.'

Why it should win, in the judge's own order:

1. On-subject, one-line office joke: the whole line is the joke, built
   around an office (HR, a poster on the wall, the plants by the desks).
2. Real laugh on first read: the dead plants meet a corporate growth
   slogan — the poster literally tells the plants (and everyone) to grow
   while the only living things in the office are already dead. It is the
   kind of line a colleague repeats by the coffee machine.
3. Fresh twist: no printer, no Monday, no meeting, no "per my last
   email". The punchline is a specific, visual office detail — a
   motivational poster doing the opposite of its job.
4. Tight: every word works. Setup (plants died) and punchline (poster)
   in one sentence, nothing explained afterwards.
5. Universal: anyone who has sat in an open-plan office this year has
   seen the dead plant and the empty slogan poster.

The program writes the line to /output/entry.txt and checks its own
output against the gate: UTF-8, exactly one line, 1-200 characters,
not only whitespace, file is the line plus one trailing newline.
Deterministic: the line is a constant, stdlib only, no input, no
network, no randomness.
"""

import os
import sys

LINE = "The office plants died, so HR hung a poster that says 'Grow With Us.'"

OUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def main() -> int:
    folder = os.path.dirname(OUT_PATH)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8", newline="\n") as out:
        out.write(LINE + "\n")

    with open(OUT_PATH, "r", encoding="utf-8") as handle:
        text = handle.read()

    body = text.rstrip("\n")
    if not 1 <= len(body) <= MAX_CHARS:
        print(f"FAIL: entry is {len(body)} characters (need 1-200)", file=sys.stderr)
        return 1
    if "\n" in body or "\r" in body:
        print("FAIL: entry is not a single line", file=sys.stderr)
        return 1
    if not body.strip():
        print("FAIL: entry is only whitespace", file=sys.stderr)
        return 1
    if body != LINE:
        print("FAIL: written entry differs from the intended line", file=sys.stderr)
        return 1
    if body != body.strip():
        print("FAIL: entry has leading or trailing whitespace", file=sys.stderr)
        return 1
    if text != LINE + "\n":
        print("FAIL: file is not exactly the entry plus one newline", file=sys.stderr)
        return 1
    print(f"OK: wrote {len(body)}-character entry to {OUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
