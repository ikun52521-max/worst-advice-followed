#!/usr/bin/env python3
"""One Line: The Worst Advice You Ever Actually Followed (make.fun entry).

Writes a single confessional line (1-140 characters) to /output/entry.txt.
Falls back to a local output/entry.txt when /output is not writable.

The line is validated strictly before writing: it must be one clean
sentence with no tabs, control characters, doubled spaces, or links,
so what lands in entry.txt is exactly the intended single line.
"""

import os
import sys

LINE = (
    '"Just wing the wedding speech," they said -- I did, and now '
    "I'm banned from three families and one buffet."
)


def validate(line: str) -> None:
    """Fail loudly if LINE drifts from the one-line gate rules."""
    assert isinstance(line, str), "line must be a str"
    assert 1 <= len(line) <= 140, f"line is {len(line)} chars, gate is 1-140"
    assert line.strip(), "line must not be only whitespace"
    assert line == line.strip(), "line must not have leading/trailing space"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    assert "\t" not in line, "line must not contain tabs"
    assert "  " not in line, "line must not contain double spaces"
    lowered = line.lower()
    assert "http://" not in lowered and "https://" not in lowered, "no links"
    assert "www." not in lowered, "no links"
    for ch in line:
        assert ord(ch) >= 32 and ord(ch) != 127, f"control char {ch!r} in line"
    line.encode("utf-8")  # must be valid UTF-8 text


def main() -> int:
    validate(LINE)
    text = LINE + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
        target = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(text)
        target = "output/entry.txt"
    print(f"wrote {len(LINE)} chars to {target}: {LINE}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
