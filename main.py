#!/usr/bin/env python3
"""A fridge, awake at 3am, sends exactly one text and goes quiet.

The humour sits in the bookkeeping: somebody has been auditing the
butter, the count is oddly precise, and the sign-off offers silence
at a price. Nothing is explained, because the appliance knows the
owner already understands which midnight snack left the evidence.
Cold storage, warm accusation, one line, no follow-up message.
"""

import os
from pathlib import Path

MESSAGE = (
    "3am. I counted four teeth marks in the butter. "
    "Don't worry, I keep secrets cold."
)


def destination() -> Path:
    chosen = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    return Path(chosen)


def main() -> None:
    target = destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(MESSAGE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
