#!/usr/bin/env python3
"""The Fridge Texts at 3AM: one dry text from the fridge to its owner.

Three beats, scored in one read: a specific object (the butter), a
quietly tallied number that is not just the hour (four teeth marks),
and a closing clause that bills the owner's dignity instead of
explaining the laugh (secrets kept cold). The fridge never raises
its voice; it just keeps the evidence chilled, and the tally exact.
"""

import os
from pathlib import Path

LINE = (
    "3am. I counted four teeth marks in the butter. "
    "Don't worry, I keep secrets cold."
)


def main() -> None:
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
