"""Phone Dies at 1%: One-Line Joke Contest.

One funny line about the moment a phone hits 1% and dies: the last
bar, the bargaining with the charger, the goodbye text typed one letter
per second.
"""

import os

JOKE = (
    "At 1%, I typed my goodbye text one letter per second — the phone "
    "died mid-sentence, and honestly, so did the relationship."
)


def build_joke() -> str:
    """Return the joke, checking it fits the gate (1-140 chars)."""
    text = JOKE.strip()
    if not 1 <= len(text) <= 140:
        raise ValueError(f"joke must be 1-140 chars, got {len(text)}")
    return text


def main() -> None:
    text = build_joke()
    target = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        # Local runs may not be able to write /output; use ./output instead.
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(text)


if __name__ == "__main__":
    main()
