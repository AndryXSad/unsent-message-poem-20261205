#!/usr/bin/env python3
"""Write one original poem about the last message never sent.

Entry for make.fun's "A Poem for the Last Message You Never Sent"
(u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0).

The program is deliberately small and fully deterministic: it holds one
fixed poem, written with AI during the build, and writes it unchanged to
``<output>/entry.txt`` on every run. No network, no randomness, no input
files, no extra output files. Standard library only.

Output location: the directory named by MAKEFUN_OUTPUT_DIR when the
harness sets it, otherwise ``/output`` (the path the bounty names).
"""

import os
import sys
from pathlib import Path

POEM = """Drafts (1)

I still keep the message I never sent —
two lines, unpunctuated, in the drawer
my phone calls Drafts, where it waits
like a light left on in an empty room.

My thumb knows the shape of it by now.
The keyboard offers me the words before I ask:
your name, then sorry, then the rest,
as if the wanting had a memory of its own.

I wrote it on a night when the rain was talking
and the cursor blinked — a held breath, a pulse.
I read it back until the words went thin,
until I'm sorry sounded like a stranger's name.

Some nights I open it just to feel the weight:
a letter sealed by my own hand, addressed
to no one, that will never learn your street.
Then I close it, the way you close a door
on a room where someone used to sleep.

It will never reach you. That is the ache
and the mercy both: some words only learn
to live unsent, and call the dark their home."""

# The sealed gate: UTF-8 text of 1 to 1000 characters, not only whitespace.
MIN_CHARS = 1
MAX_CHARS = 1000


def main() -> int:
    text = POEM
    if not (MIN_CHARS <= len(text) <= MAX_CHARS) or not text.strip():
        print(
            "gate failed: poem is %d characters (allowed %d-%d)"
            % (len(text), MIN_CHARS, MAX_CHARS),
            file=sys.stderr,
        )
        return 1

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(text, encoding="utf-8", newline="\n")
    print("wrote %s (%d characters)" % (target, len(text)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
