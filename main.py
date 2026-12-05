#!/usr/bin/env python3
"""Your Job in 2027: The Sharpest Line.

Writes one sentence to /output/entry.txt: a prediction about what AI
does to one specific job by 2027. Python 3.13 standard library only.
"""

import os

ENTRY = (
    "By 2027 the code reviewer's job is approving pull requests an AI wrote, "
    "an AI reviewed, and a human gets blamed for merging."
)


def main() -> None:
    # Gate: exactly one sentence, 1-140 characters including the newline.
    assert ENTRY.count(".") == 1 and 1 <= len(ENTRY) + 1 <= 140
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
