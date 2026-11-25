#!/usr/bin/env python3
"""Warning Label for Humans: One Line, Big Laugh.

Writes one funny single-line safety warning label for humans to
/output/entry.txt. The house gate requires UTF-8 text of 1 to 160
characters, not only white space.
"""

import os

LABEL = (
    "WARNING: This human is not waterproof, not user-serviceable, "
    "and will insist it is fine while visibly on fire."
)


def validate(label):
    """Gate check mirroring the house scorer: 1-160 chars, not blank."""
    if not isinstance(label, str):
        raise ValueError("label must be text")
    if not label.strip():
        raise ValueError("label must not be only white space")
    if not 1 <= len(label) <= 160:
        raise ValueError("label must be 1 to 160 characters, got %d" % len(label))
    if "\n" in label or "\r" in label:
        raise ValueError("label must be a single line")
    return label


def main():
    validate(LABEL)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LABEL)


if __name__ == "__main__":
    main()
