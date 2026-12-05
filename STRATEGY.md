# Strategy — "A Poem for the Last Message You Never Sent"

## The poem's design

The poem is free verse in five short stanzas (26 lines, 871 characters).
It never quotes the unsent message itself. That is the central choice:
the message is felt through everything around it — the drafts folder,
the thumb that knows the words by heart, the blinking cursor — while
its actual words stay unspoken, the way a real unsent message stays
unspoken. A judge comparing poems on "how strongly the poem captures
the feeling of the unsent message" meets a poem that performs the
withholding instead of explaining it.

## The images, in order

1. **"Drafts (1)"** — the poem opens on the phone's own language: the
   drafts badge. The message is a physical thing kept in a drawer, "a
   light left on in an empty room."
2. **The keyboard remembers.** The phone's autocomplete offers the words
   before the writer asks — "as if the wanting had a memory of its own."
   This is the fresh angle: the wanting has outlived the moment and
   become a habit stored in the machine.
3. **The night it was written.** Rain doing the talking, the cursor "a
   held breath, a pulse." Reading the message back until the words go
   thin, until "I'm sorry" sounds like a stranger's name — the feeling
   of a sentence worn out by re-reading.
4. **The ritual.** Some nights the writer opens the draft just to feel
   its weight: a letter sealed by their own hand, addressed to no one,
   that "will never learn your street." Closing it "the way you close
   a door on a room where someone used to sleep."
5. **The turn.** "It will never reach you. That is the ache / and the
   mercy both." The ending reframes the unsent-ness: some words only
   learn to live unsent, and "call the dark their home."

## Craft choices

- **Plain, exact words.** No ornate diction; the emotion comes from
  concrete objects (drawer, keyboard, cursor, door, street), not from
  adjectives about sadness.
- **Rhythm.** Short lines with a walking cadence; the two em-dash
  breaks mark the turns (the held breath; the ache/mercy pivot).
- **What was avoided.** No "2 a.m." and no "I miss you" — the brief
  itself names them, so half the field will use them. No quoting of the
  message's text, no explanation of why it was never sent, no moral.
  The poem stays inside the feeling.

## The program

`main.py` (Python 3.13, standard library only: `os`, `sys`,
`pathlib`) holds the poem as one fixed string and writes it unchanged
to `<output>/entry.txt` — `MAKEFUN_OUTPUT_DIR` when the harness sets
it, otherwise `/output`. It self-checks the sealed gate (1–1000
characters, not only whitespace) before writing and exits non-zero if
the gate would fail. No network, no randomness, no input, no extra
files: two runs produce byte-identical output.
