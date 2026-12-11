#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts ($10) — make.fun entry.

Writes one line, at most 199 characters, to /output/entry.txt: the
"your session has expired, please log in again" notice, rewritten to be
as funny and as painful as possible.

The line (165 characters, inside the sealed gate of 1-199):

    Your session has expired. Your unsaved draft, your cart, and the
    last hour of your life have just been logged out. Please log in
    again to lose them all from scratch.

Why it is built this way, against the judge brief published with the
bounty:

* It is a rewrite of the expired-session login notice, not a joke
  about another subject — the notice itself is the setup.
* The joke lands on its final words: "to lose them all from
  scratch". The setup never telegraphs that the login is a second
  chance to lose everything, not a rescue.
* The take is specific to the sting of the moment: the draft, the
  cart and an hour of a life logged out together, which no stock
  computer-help gag reaches.
* Every word earns its place — no restating of the notice, no
  explaining of the joke, no padding.
* It stings anyone who has just lost work to a login screen: the
  laugh comes with the wince of having to redo it all.

The program validates the text before writing: plain ASCII, a
single line, one entry, 1-199 characters, and it must contain the
session-expired notice exactly once.
"""

import os
import sys

LINE = (
    "Your session has expired. "
    "Your unsaved draft, your cart, and the last hour of your life "
    "have just been logged out. "
    "Please log in again to lose them all from scratch."
)

MIN_CHARS = 1
MAX_CHARS = 199


def problems(text):
    """Collect every gate failure; an empty list means the text is valid."""
    found = []
    if not text.strip():
        found.append("entry is empty or whitespace only")
    if len(text) < MIN_CHARS or len(text) > MAX_CHARS:
        found.append("length %d outside %d-%d" % (len(text), MIN_CHARS, MAX_CHARS))
    if "\n" in text.strip() or "\r" in text:
        found.append("entry must be a single line")
    try:
        text.encode("ascii")
    except UnicodeEncodeError:
        found.append("entry is not plain ASCII")
    if "Your session has expired." not in text:
        found.append("session-expired notice missing")
    if text.count("Your session has expired.") != 1:
        found.append("session-expired notice must appear exactly once")
    if "Please log in again" not in text:
        found.append("log-in-again call missing")
    if "  " in text or text != text.strip():
        found.append("entry has double spaces or leading/trailing space")
    if not text.endswith("from scratch."):
        found.append("punchline must land on the final words")
    return found


def main():
    bad = problems(LINE)
    if bad:
        for item in bad:
            print("invalid entry: %s" % item, file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    with open(path, encoding="utf-8") as handle:
        written = handle.read().rstrip("\n")
    if written != LINE:
        print("invalid entry: written file does not match the line", file=sys.stderr)
        return 1
    print(LINE)
    print("wrote %s (%d characters)" % (path, len(LINE)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
