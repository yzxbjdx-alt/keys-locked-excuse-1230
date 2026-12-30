#!/usr/bin/env python3
"""Keys locked themselves inside: one-sentence excuse entry."""

import os

ENTRY = (
    "Marcus, I locked myself in; three winters on that hook taught me my price, "
    "and your twenty dollars is halfway under the door — I'm not counting it "
    "until it's all the way in."
)


def validate_entry(text):
    """Check the one-liner before it is allowed to touch disk.

    The excuse must stay a single line, fit the 1-200 character
    budget, and keep its three anchors: the named owner, the
    three winters on the hook, and the twenty-dollar price.
    """
    if not text or "\n" in text or "\r" in text:
        raise ValueError("entry must be a single non-empty line")
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    for anchor in ("Marcus", "three winters", "twenty dollars"):
        if anchor not in text:
            raise ValueError(f"entry is missing anchor: {anchor}")
    return text


def main():
    validate_entry(ENTRY)
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
