"""One line about a bowl that tastes like being looked after.

This script guards the line's shape -- present, single, printable,
and within budget -- then serves it to the expected output file.
"""

from pathlib import Path

SENTENCE = "Mom's tomato-and-egg noodles taste like home because the eggs fry until their edges lace, then tomato juice — never water — softens the noodles while she judges your appetite by eye."
CHAR_BUDGET = 199


def check_the_bowl(text):
    if text == "" or text.isspace():
        raise ValueError("an empty bowl feeds nobody")
    if len(text.splitlines()) != 1:
        raise ValueError("the recipe fits on a single line")
    if "\t" in text:
        raise ValueError("no tabs at the table")
    for ch in text:
        if ord(ch) < 0x20 or ord(ch) == 0x7F:
            raise ValueError("control characters spoil the broth")
    if len(text) > CHAR_BUDGET:
        raise ValueError(f"{len(text)} characters overflow the {CHAR_BUDGET}-char bowl")
    if "noodles" not in text.lower():
        raise ValueError("a bowl of home must mention its noodles")


def serving_spot():
    counter = Path("/output")
    return (counter / "entry.txt") if counter.exists() else Path("./entry.txt")


def main():
    check_the_bowl(SENTENCE)
    serving_spot().write_bytes(SENTENCE.encode("utf-8"))
    print(SENTENCE)


if __name__ == "__main__":
    main()
