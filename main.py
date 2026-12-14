"""A tiny keepsake for a dumpling trick that hides soup inside the fold."""

import os

PEA_OF_BROTH_LINE = (
    "Grandma's pork dumplings taste like home because she folds a pea of "
    "frozen broth into each one, so the first bite bursts before you can "
    "say you're full."
)


def pinch_the_pleats(line: str) -> str:
    """Check the one-liner the way fingers check a sealed dumpling edge."""
    if "\n" in line or "\r" in line:
        raise ValueError("the entry must stay on a single line")
    if "\t" in line:
        raise ValueError("tabs would wrinkle the wrapper")
    for ch in line:
        if ord(ch) < 32 or ord(ch) == 127:
            raise ValueError("control characters do not belong at the table")
    lowered = line.lower()
    for needed in ("dumplings", "frozen broth", "grandma", "bursts"):
        if needed not in lowered:
            raise ValueError(f"missing the flavour of {needed!r}")
    if not line.endswith(".") or line.count(".") != 1:
        raise ValueError("let the sentence land with exactly one final full stop")
    if not 80 <= len(line) <= 220:
        raise ValueError("one line, but not a cramped or sprawling one")
    if line != line.strip():
        raise ValueError("trim the stray flour from both ends")
    return line


def serve_from_the_steamer() -> None:
    ready = pinch_the_pleats(PEA_OF_BROTH_LINE)
    print(ready)
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as tray:
            tray.write(ready + "\n")


if __name__ == "__main__":
    serve_from_the_steamer()
