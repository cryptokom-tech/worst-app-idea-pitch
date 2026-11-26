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


def _validated_entry_text(value: object) -> str:
    """Return the stripped entry text after strict gate validation.

    The gate is a single line of 1-240 characters written as UTF-8.
    Rejecting non-string values and unencodable text here keeps a
    malformed LINE from ever reaching the output file.
    """
    if type(value) is not str:
        raise TypeError("entry line must be a string")
    text = value.strip()
    if not text or len(text) > 240:
        raise ValueError("entry line must be 1-240 characters")
    if "\n" in text or "\r" in text or len(text.splitlines()) != 1:
        raise ValueError("entry line must be a single line")
    try:
        encoded = text.encode("utf-8", errors="strict")
        decoded = encoded.decode("utf-8", errors="strict")
    except UnicodeError as exc:
        raise ValueError("entry line must be valid UTF-8") from exc
    if decoded != text:
        raise ValueError("entry line must round-trip as UTF-8")
    return text


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    try:
        text = _validated_entry_text(LINE)
    except (TypeError, ValueError) as exc:
        print(str(exc), file=sys.stderr)
        return 1
    payload = (text + "\n").encode("utf-8", errors="strict")
    with open(path, "wb") as f:
        f.write(payload)
    with open(path, "rb") as f:
        written = f.read()
    if written != payload:
        print("entry output verification failed", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
