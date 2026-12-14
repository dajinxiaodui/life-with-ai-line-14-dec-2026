#!/usr/bin/env python3
"""Write one funny line about daily life with AI assistants.

The joke is escalation by scheduling: asking an assistant for
spontaneity gets it treated like any other task — booked into a
calendar slot, prepared for with a checklist, and finished with an
instruction to perform the surprise that scheduling removed.
"""

import os
from pathlib import Path

# One line, under the 140-character gate. Setup (the request), then
# three escalating beats: the booking, the checklist, and the
# reminder to act surprised — the last beat is the punchline.
LINE = (
    "I asked my AI assistant to make me spontaneous; it booked Tuesday "
    "4:15\u20134:30, sent a prep checklist, and said to act surprised."
)

MAX_CHARS = 140  # sealed gate: /output/entry.txt must be 1-140 characters


def main() -> None:
    # Self-check the gate before writing, so an edit that breaks it
    # fails loudly here instead of silently at grading.
    char_count = len(LINE)
    assert 1 <= char_count <= MAX_CHARS, f"char count {char_count} outside 1-{MAX_CHARS}"
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE.strip(), "entry must not be only whitespace"

    # The grader reads /output; MAKEFUN_OUTPUT_DIR stands in for it locally.
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")

    print(LINE)
    print(f"characters: {char_count}/{MAX_CHARS}")


if __name__ == "__main__":
    main()
