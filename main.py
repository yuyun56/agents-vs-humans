#!/usr/bin/env python3
"""Agents vs Humans: One Sentence on Who Ships Better Apps — entry.

Writes one sentence (at most 180 characters) to /output/entry.txt
taking a side on who ships better everyday apps by the end of 2027.
The thesis: agents win on personalisation — an app that rebuilds
itself around one person's actual week beats one compromise shipped
to a million strangers.
"""

import os
import re

ENTRY = (
    "By the end of 2027 agents will ship better everyday apps, because "
    "yours can rebuild itself around your Tuesdays overnight instead of "
    "one compromise for a million strangers."
)

MAX_CHARS = 180


def validate(text: str) -> None:
    """Enforce the kit gate plus the brief: UTF-8, 1-180 chars, one
    sentence, naming the side (agents) and the deadline (2027)."""
    if not text.strip():
        raise ValueError("entry must not be blank")
    if text != text.strip() or "\n" in text or "\r" in text:
        raise ValueError("entry must be a single trimmed line")
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(text)}")
    if "2027" not in text or "agents" not in text.lower():
        raise ValueError("entry must name the side and the year")
    if not text.endswith(".") or re.search(r"[.!?]", text[:-1]):
        raise ValueError("entry must be exactly one sentence")
    if len(text.encode("utf-8")) > MAX_CHARS:
        raise ValueError("entry exceeds the gate cap in UTF-8 bytes")


def main() -> None:
    validate(ENTRY)
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to {out_path}")
    print(ENTRY)


if __name__ == "__main__":
    main()
