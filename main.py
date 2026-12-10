"""One Line for 2027: Bitcoin and AI — make.fun bounty entry.

Writes one line of text to /output/entry.txt (200 characters max, UTF-8).
"""

import os

ENTRY = (
    "By the end of 2027, Bitcoin clears $150,000 as AI agents become its biggest new buyers, running treasuries no human ever touches."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
