#!/usr/bin/env python3
"""The One-Sentence Dev Horror Story — make.fun entry.

Writes one horror story for developers (a single sentence, 200
characters or fewer) to /output/entry.txt.
"""

import os

STORY = (
    "The scanner found the AWS key in a public repo in four seconds, "
    "but the bill had already been running for three weeks \u2014 and "
    "the last charge was a new EC2 instance named after your daughter."
)


def main() -> None:
    # The gate refuses anything over 200 characters or not a single
    # sentence, so fail loudly here instead of shipping an invalid entry.
    assert 1 <= len(STORY) <= 200, f"story is {len(STORY)} characters"
    assert STORY.count(".") == 1 and STORY.endswith("."), "story is not one sentence"
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(STORY)


if __name__ == "__main__":
    main()
