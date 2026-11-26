#!/usr/bin/env python3
"""The Postmortem That Made Us Laugh — make.fun entry.

Writes one short account (two sentences, under 400 characters) of an AI
coding agent misunderstanding a request and wrecking the code it was given,
to /output/entry.txt. Deterministic, stdlib only, no network, no clock,
no environment variables.
"""

import os

ENTRY = (
    "I asked the agent to rename one variable; it renamed the variable, "
    "every comment mentioning it, the README, the database column, and "
    "\u2014 for consistency \u2014 my git username. "
    "The code compiled, but nothing else in the company did."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Self-check gate: the file just written must be byte-identical to ENTRY.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt does not match ENTRY"
    assert 1 <= len(written) <= 400, "entry must be 1-400 characters"
    assert written.strip(), "entry must not be only whitespace"
    print(ENTRY)


if __name__ == "__main__":
    main()
