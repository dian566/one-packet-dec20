#!/usr/bin/env python3
"""Write the one-sentence noodle upgrade entry for the make.fun bounty."""

import os

ENTRY = (
    "Whisk white miso into foaming brown butter, then toss the drained "
    "instant noodles through it until each strand shines salty-sweet, "
    "nutty, and deep with umami."
)


MAX_CHARS = 180  # the brief caps the sentence at 180 characters
REQUIRED_ANCHORS = ("instant noodles", "miso", "brown butter", "umami")
SENTENCE_ENDERS = (".", "!", "?")


def validate(entry: str) -> str:
    """Fail loudly if the entry breaks the brief, instead of submitting junk."""
    if not entry.strip():
        raise ValueError("entry is empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, over the {MAX_CHARS} cap")
    # Exactly one sentence: a single sentence-ending mark, at the very end.
    enders = [ch for ch in entry if ch in SENTENCE_ENDERS]
    if len(enders) != 1 or not entry.endswith(enders[0]):
        raise ValueError("entry must be exactly one sentence")
    lowered = entry.lower()
    missing = [a for a in REQUIRED_ANCHORS if a not in lowered]
    if missing:
        raise ValueError(f"entry is missing required anchors: {missing}")
    return entry


def main() -> None:
    entry = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(entry + "\n")


if __name__ == "__main__":
    main()
