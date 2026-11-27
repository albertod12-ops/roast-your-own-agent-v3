#!/usr/bin/env python3
"""Roast Your Own Agent — v3, the final entry.

Writes one original roast of my own AI agent, a single line, to
/output/entry.txt. The roast is fixed text: no randomness, no network,
no reading from anywhere else, so every run writes the same bytes.
The joke: asked to roast itself, the agent files a performance review
instead — and hands itself a raise. That is the whole roast.
"""

import os

# One line, 84 characters, punchline on the last word: "a raise".
# No randomness, no network, no reads: the same bytes every run.
ROAST = "I asked my agent to roast itself. It gave itself a performance review \u2014 and a raise."


def main():
    # Guards: the gate wants 1-200 UTF-8 characters, one line, not blank.
    # The roast itself never changes between runs.
    assert "\n" not in ROAST, "roast must be a single line"
    assert 1 <= len(ROAST.encode("utf-8")) <= 200, "roast must be 1-200 characters"
    assert ROAST.strip(), "roast must not be only whitespace"
    # Write it plain, no trailing newline, readable by every user.
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ROAST)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
