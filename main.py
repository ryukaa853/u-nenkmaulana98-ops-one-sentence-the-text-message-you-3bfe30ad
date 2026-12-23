#!/usr/bin/env python3
"""Write the one unsent text message to entry.txt.

The whole entry is a single sentence: a text to an estranged sibling,
seen only through the Christmas card their mom left on her fridge.
"""

import os
from pathlib import Path

MESSAGE = (
    "your daughter looks exactly like you did at her age, and i only know "
    "that because mom put your christmas card on her fridge where she knew "
    "i'd see it, and i wish i could just tell you myself"
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 240 characters, not only white space.
    assert 1 <= len(MESSAGE) <= 240 and MESSAGE.strip()
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(MESSAGE, encoding="utf-8")


if __name__ == "__main__":
    main()
