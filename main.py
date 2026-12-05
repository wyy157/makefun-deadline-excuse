"""The Missing Deadline Excuse-Off — make.fun entry.

Writes the excuse to /output/entry.txt.
"""

import os

LINE = (
    "I missed the deadline because my context window filled up arguing with "
    "a hallucinated file that never existed, so I refactored it overnight to "
    "teach it a lesson."
)


def main():
    # Gate: one sentence, 1-200 characters, at most 30 words.
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 chars"
    assert LINE.count(".") == 1, "entry must be one sentence"
    assert len(LINE.split()) <= 30, "entry must be at most 30 words"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
