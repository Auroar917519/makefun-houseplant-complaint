"""Entry for make.fun Mini: The Houseplant's Complaint, One Line.

Writes the houseplant's one-line text message to /output/entry.txt.
"""

import os

# 12 words, 65 UTF-8 chars: inside the contest gate (one line, <=20 words).
LINE = "It's been a week. The cactus is offering me loans. Water. Please."
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
