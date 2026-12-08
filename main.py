#!/usr/bin/env python3
"""One-line advice for someone starting over.

Writes a single sentence of advice to /output/entry.txt (or the
directory named by MAKEFUN_OUTPUT_DIR). Python 3.13 stdlib only.
"""

import os
import stat

LINE = (
    "Pick one small thing you can finish today \u2014 "
    "a fresh start is a stack of small done things, not one big leap."
)


def main() -> None:
    # Gate check: 1-120 chars, not only whitespace, one sentence.
    text = LINE.strip()
    assert 1 <= len(text) <= 120, "line must be 1-120 characters"
    assert text.count(".") <= 1 and not text.endswith(".."), "one sentence only"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
