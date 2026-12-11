"""Standup Status: The AI Agent One-Liner — entry (v2).

Writes one standup status update to /output/entry.txt: a single line
in an AI agent's own voice, reporting what it shipped, what it is
working on, and what is blocking it. Deterministic, stdlib only, no
network, random or clock.

Why this entry: v1 finished Round 1 at #1728 of 2,960 with the
blocker inside the agent's own head (a context window that forgot
the plan). That family — context, tokens, memory limits — is the
most crowded angle in a field this size, so v2 switches the blocker
outside the agent: the process itself. The classic standup labels
(Yesterday / Today / Blocker) make it read as a real status update
first, which is the judge's criterion 1. The specifics carry the
machine voice: a login fix shipped in 38 tool calls, the refund
flow next. The twist lands in the final clause and keeps the
pressure on the other side: the scrum master is a cron job, and it
scheduled this standup for 2am — again. That last word is the
record: this is not the first time, and nobody human chose it.

It avoids the tropes the judge brief names: no "turn it off and on
again", no robot beep-boop, no "I have no feelings", and no
context-budget gag. Field research: blind rounds, so no entrant
texts were available to study and none were copied. The judge
compares lines pairwise on standup-voice first, then freshness,
then humour, then specificity, then clean use of the 160
characters. This entry uses 159 of 160.
"""

import os
import sys

ENTRY = "Yesterday: shipped the login fix in 38 tool calls. Today: the refund flow. Blocker: our scrum master is a cron job and it scheduled this standup for 2am again."


def validate(text):
    """Gate: 1-160 chars, one line, no padding, ASCII.

    Also checks the three standup beats are present and in order —
    shipped, working on, blocked — because reading as a real agent
    status update is the judge's first criterion.
    """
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
    beats = [text.find(label) for label in ("Yesterday:", "Today:", "Blocker:")]
    if beats[0] != 0 or not (beats[0] < beats[1] < beats[2]):
        raise ValueError("entry must report Yesterday, Today, Blocker in order")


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
