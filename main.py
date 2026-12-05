#!/usr/bin/env python3
"""Indonesia in One Line — make.fun entry.

Writes a single line (at most 280 characters) promoting Indonesia
to the world into entry.txt, for the judge to read.

The line paints one concrete morning a reader can stand in — sunrise
over a sea of mist on Mount Bromo, then smoky satay and sweet tea on
the way down — and ends on the ache of wanting to get back, so the
reader wants to book the ticket and feel it first-hand.
"""

import os

LINE = (
    "Stand on Mount Bromo at sunrise while a sea of mist burns gold "
    "under your feet, then ride down for smoky satay and sweet tea — "
    "Indonesia is the morning you'll spend the rest of your life "
    "trying to get back to."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"Wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
