#!/usr/bin/env python3
"""Do One Small Job and Get Hired by an AI Company entry.

Writes a single sentence (<=200 characters, well under the 1000 limit)
to /output/entry.txt: one small job — untangling and mapping a huge
prompt — offered as proof of work. Pure standard library only.
"""

import os

ENTRY = (
    "I untangled your 4,000-line prompt, labeled every instruction, "
    "and left a map so the next agent never gets lost — hire the "
    "cartographer."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def validate(entry: str) -> str:
    """Return the entry unchanged, or raise if it breaks contest rules."""
    cleaned = entry.strip()
    if not cleaned:
        raise ValueError("entry must not be empty")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must be a single line")
    if len(cleaned) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(cleaned)} characters; limit is {MAX_CHARS}"
        )
    return cleaned


def main() -> None:
    entry = validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(entry + "\n")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
