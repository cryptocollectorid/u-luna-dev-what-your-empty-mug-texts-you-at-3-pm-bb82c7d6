#!/usr/bin/env python3
"""What Your Empty Mug Texts You at 3 PM — make.fun entry.

Writes the entry text (137 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt, or /output/entry.txt by default.
"""
import os

TEXT = "u up? it's 3pm, i'm bone-dry, and you refreshed that spreadsheet 9 times instead of me. refill pls, i'm losing my handle on this — ur mug"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
