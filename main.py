#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup — make.fun entry.

Writes the entry line to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output).
Stdlib only, deterministic, no network. Run as the grader does:
    python3 -P -s main.py
"""

import os
import stat

SENTENCE = (
    "Restart required to install updates. Your 40 unsaved tabs are safe "
    "\u2014 probably. Click Restart Now to learn which ones weren\u2019t."
)


def main() -> None:
    sentence = SENTENCE.strip()
    # The gate: /output/entry.txt must be UTF-8 text of 1 to 199 characters,
    # not only white space, exactly one line.
    assert 1 <= len(sentence) <= 199, f"sentence is {len(sentence)} chars"
    assert "\n" not in sentence, "entry must be a single line"
    assert sentence.strip(), "entry must not be only white space"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(sentence + "\n")
    # The grader reads /output as another user: files must be mode 0644.
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
