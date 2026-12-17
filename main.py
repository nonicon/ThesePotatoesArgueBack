#!/usr/bin/env python3
"""These Potatoes Argue Back.

Writes one sentence, well under the 25-word limit, that explains a modern
job to a grandmother in plain words: a content moderator tossing rotten
comments the way she would sort bad potatoes, with one difference.
"""

import os
import sys

# The submitted line leads with the job title, then leans on a familiar
# kitchen chore does the explaining, and the final clause lands the joke.
LINE = (
    "Grandma, I'm a content moderator: I toss strangers' rotten comments "
    "like bad potatoes, except these potatoes argue back."
)


def output_dir() -> str:
    """Return where entry.txt belongs, honouring the grader's override."""
    return (
        os.environ.get("OUTPUT_DIR")
        or os.environ.get("MAKEFUN_OUTPUT_DIR")
        or "/output"
    )


def main() -> int:
    # Self-checks before writing: one sentence, at most 25 words, and
    # comfortably inside the gate's 1-to-200-character window.
    words = LINE.split()
    assert 1 <= len(words) <= 25, f"word count out of range: {len(words)}"
    assert LINE.endswith(".") and LINE.count(".") == 1, "not one sentence"
    assert 1 <= len(LINE) <= 200, f"character count out of range: {len(LINE)}"

    out = output_dir()
    os.makedirs(out, exist_ok=True)
    # Write only entry.txt; never remove the output directory itself,
    # which the grader mounts as a volume.
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
