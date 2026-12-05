#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You.

Prints the cat's one-line review of its human and writes the exact same
text to entry.txt inside $MAKEFUN_OUTPUT_DIR (default /output).

The brief: ONE line, at most 120 characters, nothing else. The review
hinges on a single concrete feline detail -- the laptop that is now a bed.
"""

import os

LINE = (
    "Five stars for the warm laptop bed; one star deducted — "
    "he keeps stealing it back to 'work'."
)


def main() -> None:
    # Enforce the brief at runtime: a single line, at most 120 characters.
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE == LINE.strip(), "entry must not have leading/trailing whitespace"
    assert len(LINE) <= 120, f"entry is {len(LINE)} characters, over the 120 limit"

    print(LINE)

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
