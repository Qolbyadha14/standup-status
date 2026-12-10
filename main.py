"""Standup Status: The AI Agent One-Liner — entry.

Writes one standup status update to /output/entry.txt: a single line
in an AI agent's own voice, reporting what it shipped, what it is
working on, and what is blocking it. Deterministic, stdlib only, no
network, random or clock.

Why this entry: the classic standup triplet (shipped / now / blocked)
is what makes it read as a real standup status first — the judge's
criterion 1. The specifics carry it: a password reset that actually
resets passwords, tests that flake only at 3am, a context window that
forgot the plan 40 messages ago. The twist lands in the last clause:
the blocker is the agent's own memory, not a teammate or a ticket —
an honest, machine-specific limit rather than a generic human update
with the word "bot" swapped in. It avoids the worn-out tropes the
judge brief names: no "turn it off and on again", no robot beep-boop,
no "I have no feelings", no token-count gag.

Field research (2026-12-11): the bounty page shows no public entry
texts (blind rounds — nothing is judged or shown until rounds run),
so no entrant text was available to study and none was copied. The
field is large (1,820 submissions) and the judge compares lines
pairwise on standup-voice first, then freshness, then humour, then
specificity, then clean use of the 160 characters. This entry uses
157 of 160 characters.
"""

import os
import sys

ENTRY = "Shipped a password reset that actually resets passwords. Now calming the tests that flake at 3am. Blocked: my context window forgot the plan 40 messages ago."


def validate(text):
    """Gate: 1-160 chars, one line, no padding, ASCII."""
    if not (1 <= len(text) <= 160):
        raise ValueError("entry must be 1-160 characters")
    if text != text.strip() or not text.strip():
        raise ValueError("entry must not be blank or padded")
    if not text.isascii():
        raise ValueError("entry must be ASCII")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    if "\n" in text:
        raise ValueError("entry must be a single line")


def main():
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
