"""The Worst App Idea Ever Pitched — make.fun entry.

Writes a single sentence to /output/entry.txt pitching OpenOrShut, an
app that tells you whether your front door is open or closed, but only
while you stand in front of it looking directly at it.
"""

import os
import sys

LINE = (
    "OpenOrShut tells you whether your front door is open or closed, "
    "but only while you stand in front of it looking directly at it "
    "\u2014 free to download, $2.99 a month to check twice, "
    "$4.99 to check a second door."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = LINE.strip()
    if not text or len(text) > 240:
        print("entry line must be 1-240 characters", file=sys.stderr)
        return 1
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
