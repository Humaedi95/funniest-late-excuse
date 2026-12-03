#!/usr/bin/env python3
"""Funniest Late Excuse: One Sentence, Judged.

Writes a single-sentence excuse for arriving late to a meeting to
/output/entry.txt (or $OUTPUT_PATH when set, for local testing).

The excuse is a fixed, hand-crafted line: an everyday office object
behaves impossibly and traps the speaker, with the joke landing on a
twist at the very end.
"""

import os

EXCUSE = (
    "Sorry I'm late \u2014 the office printer unionized overnight, "
    "seized my laptop as a hostage, and only released it after I "
    "negotiated its demand for a long weekend."
)


def main() -> None:
    text = EXCUSE.strip()

    # Self-checks against the gate: 1-199 chars, one sentence, no newline.
    # The gate counts the file's characters, so the checks run on the exact
    # text that is written (a single trailing newline is added on write).
    assert text and not text.isspace(), "excuse must not be blank"
    assert 1 <= len(text) <= 199, f"excuse is {len(text)} chars"
    assert text.count(".") == 1, "excuse must be exactly one sentence"
    assert text.endswith("."), "excuse must end with a period"
    assert not any(c in text for c in "!?"), "no extra sentence enders"
    assert "\n" not in text, "excuse must not contain a newline"

    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
