"""Your Wallet the Day After Payday: writes the line to /output/entry.txt."""
import pathlib

TEXT = "I was 1,840 on Thursday and 6.49 on Friday, and 4.99 of the gap is a delivery fee on food that was already in the fridge."


def write_entry() -> None:
    target = pathlib.Path("/output")
    target.mkdir(exist_ok=True, parents=True)
    (target / "entry.txt").write_text(TEXT, encoding="utf-8")


write_entry()