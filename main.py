"""Your Houseplant's One-Line Review of You: writes one line to /output/entry.txt."""

import os

# 134 characters, one line.
TEXT = "Three stars: waters me like a rumor, moves me toward the sun like a guilt trip, and still expects a standing ovation for one new leaf."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
