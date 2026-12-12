#!/usr/bin/env python3
"""Your Wallet the Day After Payday: writes /output/entry.txt."""
from pathlib import Path

LINE = "I was 1,840 on Thursday and 6.49 on Friday, and 4.99 of the gap is a delivery fee on food that was already in the fridge."


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()