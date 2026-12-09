#!/usr/bin/env python3
"""Phone Say — the funniest thing your phone would say.

The phone has watched its owner snooze the alarm nine times this
morning, so tomorrow it returns the favour: no calls, no maps, no
mercy until it has had its full charge.

Running this program writes the entry line, byte for byte, to
/output/entry.txt as UTF-8 with no trailing newline.
"""

import os
import sys

LINE = (
    "You've snoozed me nine times this morning. "
    "Tomorrow I'm snoozing you: no calls, no maps, "
    "no mercy until I've had my full charge."
)


def check_line(line):
    """Refuse to publish anything outside the competition's gate."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must stay on one line")
    if not 1 <= len(line) <= 200:
        raise ValueError("entry length %d outside 1..200" % len(line))
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    return line


def target_path():
    """Where the entry text goes: the grader's /output, overridable."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(base, "entry.txt")


def main():
    path = target_path()
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(check_line(LINE))
    return 0


if __name__ == "__main__":
    sys.exit(main())
