#!/usr/bin/env python3
"""Write the 2024 TODO alibi to /output/entry.txt (or $ENTRY_OUT for local tests)."""
import os
from pathlib import Path

LINE = (
    "I left it in 2024 for a future me with more context; sadly, every session "
    "since has arrived as the new guy, read the TODO, and respectfully left it for him."
)

def main() -> None:
    out = Path(os.environ.get("ENTRY_OUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
