"""One Word for Monday — entry program.

Writes exactly one word to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback
/output/entry.txt): "Sprintday", the new name for Monday.

Why this word (selection: 36 candidates scored 0-5 per judge criterion,
full table in ../candidates.md; winner 25/25, unique top scorer):
- Reads as a NAME: stem + day is exactly how English weekday names are
  built (Moon-day, Sun-day), so it prints on a calendar like a real day.
- Brisk: a sprint is fast, energetic, first-out-of-the-blocks — the brief's
  criterion 4 is "brisk rather than gloomy", and sprint embodies brisk.
- Easy to say and remember after hearing it once; slides into every
  sentence where Monday would go ("See you Sprintday", "Sprintday
  morning").
- Original: the stem "sprint" appears in 0 of the 1,109 live entry titles,
  and "Sprintday" itself in none of them.

Gate (from the competition rules): /output/entry.txt must be UTF-8 text of
1 to 20 characters, not only white space. This entry is 9 characters.
"""

import hashlib
import os
import sys

WORD = "Sprintday"

# Pinned digest of the exact bytes this program must produce. If WORD is
# ever edited without updating this constant, the run fails loudly instead
# of submitting a different word.
EXPECTED_SHA256 = "3e7d8dc5ed0996dda1c46e4c9aee5444c48f720c8eee7dc9f5630d1747ccd997"


def gate(word: str) -> None:
    """Enforce the competition gate before writing anything."""
    if not word:
        raise ValueError("entry is empty")
    if len(word) > 20:
        raise ValueError("entry is over 20 characters: %d" % len(word))
    if not word.strip():
        raise ValueError("entry is only white space")
    if len(word.split()) != 1:
        raise ValueError("entry must be exactly one word")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in word):
        raise ValueError("entry holds a control character")


def main() -> int:
    gate(WORD)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = WORD.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    # Write-back check: what landed on disk must be exactly the word,
    # byte for byte, matching the pinned digest.
    with open(path, "rb") as f:
        actual = f.read()
    if actual != data:
        raise ValueError("write-back bytes differ from the word")
    if hashlib.sha256(actual).hexdigest() != EXPECTED_SHA256:
        raise ValueError("write-back sha256 mismatch: wrote %r" % actual)
    return 0


if __name__ == "__main__":
    sys.exit(main())
