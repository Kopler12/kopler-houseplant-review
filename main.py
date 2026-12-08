#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You.

Writes the houseplant's one-line review of its human caretaker to
/output/entry.txt, exactly one line, 1-199 characters, UTF-8.
"""

from pathlib import Path

# The plant reviews like a weary regular: the window earns full marks for
# simply showing up every morning, while its human gets docked for treating
# watering as a guilty grand gesture instead of a habit. The joke lands
# because the plant is not angry, just keeping score with a straight face.

ENTRY = (
    "Five stars for the window, one for the man who waters me like an "
    "apology \u2014 too much, too late, then nothing for weeks."
)


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 199, f"entry must be 1-199 chars, got {len(text)}"
    assert "\n" not in text, "entry must be a single line"
    output_path.write_text(text + "\n", encoding="utf-8")
    print(f"Wrote {len(text)} characters to {output_path}")


if __name__ == "__main__":
    main()
