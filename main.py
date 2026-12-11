"""One Line for 2027: Bitcoin and AI — make.fun bounty entry.

Writes a single 2027 prediction to /output/entry.txt (UTF-8, max 200 chars).
"""

import os

PREDICTION = "Before 2027 ends, Bitcoin tops $150,000 as AI agents turn into its largest buyers, managing treasuries no human will ever touch."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(PREDICTION)


if __name__ == "__main__":
    main()
