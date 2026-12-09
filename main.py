#!/usr/bin/env python3
"""A Dog's One-Line Yelp Review (make.fun bounty).

Writes one short, funny Yelp review written by a dog to /output/entry.txt.
Pure standard library only.
"""

import os

REVIEW = (
    "The mailman came to MY door again carrying paper instead of treats - "
    "I barked until he left, which means I won. 5 stars, would defend again."
)


def main() -> None:
    text = REVIEW.strip()
    assert 1 <= len(text) <= 200, f"entry must be 1-200 chars, got {len(text)}"
    assert text == text.strip() and "\n" not in text
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
