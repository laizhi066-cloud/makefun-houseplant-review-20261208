"""Houseplant Review entry: one line, written to /output/entry.txt."""
from pathlib import Path

# 134 chars, single line.
ENTRY = "Three stars: waters me like a rumor, moves me toward the sun like a guilt trip, and still expects a standing ovation for one new leaf."



def main():
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
