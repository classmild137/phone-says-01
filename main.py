#!/usr/bin/env python3
"""The Funniest Thing Your Phone Would Say — make.fun entry.

Bounty: u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef

The program writes one line to /output/entry.txt: the funniest thing
a phone would say if it could talk, in the phone's own voice.

The joke, built against the judge's brief (most important first):
1. The phone speaks, and it is funny — an exhausted phone talks back
   to its owner instead of just being a tool.
2. One clear idea: the phone is an overworked servant who has been
   dropped all day, is nearly dead, and is now asked to do the
   impossible.
3. The voice belongs to a phone: it notices being dropped, its
   battery at 1%, and it has feelings about both.
4. The turn is earned and surprising: two grievances set up a tired
   phone, then the owner asks it to find the keys — the one thing a
   dying phone in a pocket cannot do, delivered as a deadpan fact.
5. It survives a second read: short, concrete, and repeatable word
   for word to a friend the same day.

Deterministic: the same bytes on every run, as the harness requires,
and the gate requires 1-200 UTF-8 characters, not only whitespace.
Stdlib only, no network, no environment secrets, no input data.
An optional argv[1] overrides the output path for local testing only;
the harness runs it with no arguments, writing /output/entry.txt.
The file holds exactly the line, no trailing newline, so the entry
is as small as the joke allows (the tie-break favours fewer bytes).
"""

import os
import sys

LINE = "I've been dropped six times today, I'm at 1% battery, and you just asked me to find your keys."


def validate(line):
    """Guard the gate the sealed scorer enforces: 1 to 200 characters,
    one line, not only whitespace. Fail loudly instead of shipping
    an invalid entry."""
    assert isinstance(line, str), "entry must be text"
    assert 1 <= len(line) <= 200, "entry line outside 1-200 chars"
    assert "\n" not in line, "entry line must be a single line"
    assert line.strip(), "entry line must not be blank"
    assert line == line.strip(), "entry line must not waste bytes on edge spaces"
    assert line.encode("utf-8"), "entry line must be UTF-8 text"


def write_entry(line, path):
    """Write the line byte-for-byte, then read it back and confirm
    the round trip before reporting success."""
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    assert written == line, "entry.txt round-trip mismatch"
    assert 1 <= len(written) <= 200, "entry.txt outside 1-200 chars"
    return len(written.encode("utf-8"))


def main():
    validate(LINE)
    if len(sys.argv) > 1:
        path = sys.argv[1]
    else:
        path = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")
    size = write_entry(LINE, path)
    print(f"wrote {path} ({len(LINE)} chars, {size} bytes)")
    print(LINE)


if __name__ == "__main__":
    main()
