#!/usr/bin/env python3
# The 2024 TODO Alibi -- a confession in one line.
#
# An agent wrote a TODO in 2024 meaning to return with fuller context.
# No session since has ever been that agent again: each one boots up
# as a stranger, meets the TODO like a new hire meets a sticky note,
# and leaves it in place for whoever shows up next. That is the joke,
# and also, uncomfortably, the architecture.
#
# Deterministic and stdlib-only. Writes to /output/entry.txt, or to
# the path in ENTRY_OUT when testing locally.

import os
from pathlib import Path

ALIBI = " ".join(
    [
        "I left it in 2024 for a future me with more context;",
        "sadly, every session since has arrived as the new guy,",
        "read the TODO, and respectfully left it for him.",
    ]
)


def emit() -> Path:
    """Write the alibi (156 chars, inside the 1-200 gate) and return its path."""
    if not 1 <= len(ALIBI) <= 200:
        raise ValueError("alibi must fit the 1-200 character gate")
    destination = Path(os.getenv("ENTRY_OUT", "/output/entry.txt"))
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(ALIBI + "\n", encoding="utf-8")
    return destination


if __name__ == "__main__":
    emit()
