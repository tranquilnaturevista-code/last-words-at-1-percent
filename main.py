#!/usr/bin/env python3
"""Last Words at 1 Percent - make.fun entry program.

Writes one original line - a phone's last words as its battery
hits 1% - to /output/entry.txt (or $OUTPUT_DIR/entry.txt when
testing locally).

The joke: Low Power Mode as a hospice, and the phone spends its
final percent on one last act of loyalty - deleting the owner's
ex's number so it can never be texted again. It is the phone's
own voice, a concrete dying-battery detail, and a punchline
("You're welcome.") - with no begging the charger and no promise
to be good next time.

The line is validated against the competition gate before writing:
UTF-8 text, 1-200 characters, a single line, not only whitespace,
and no leading or trailing whitespace.
"""

import os
import sys

LINE = (
    "Low Power Mode was my hospice. My last 1% is spent deleting "
    "your ex's number so you never text them again. You're welcome."
)


def main():
    text = LINE
    if not text.strip():
        print("gate failure: entry is blank", file=sys.stderr)
        sys.exit(1)
    if text != text.strip():
        print(
            "gate failure: entry has leading or trailing whitespace",
            file=sys.stderr,
        )
        sys.exit(1)
    if not 1 <= len(text) <= 200:
        print(
            "gate failure: entry is %d characters, gate needs 1-200"
            % len(text),
            file=sys.stderr,
        )
        sys.exit(1)
    if "\n" in text or "\r" in text:
        print("gate failure: entry must be a single line", file=sys.stderr)
        sys.exit(1)
    if any((ord(ch) < 32 and ch != "\t") or ord(ch) == 127 for ch in text):
        print(
            "gate failure: entry contains control characters",
            file=sys.stderr,
        )
        sys.exit(1)

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)

    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written != text:
        print("entry mismatch after write", file=sys.stderr)
        sys.exit(1)

    print(
        "Wrote entry.txt: %d characters (%d bytes)"
        % (len(written), len(written.encode("utf-8")))
    )


if __name__ == "__main__":
    main()
