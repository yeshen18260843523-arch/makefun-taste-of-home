"""Entry for the make.fun contest: Taste of Home: One Line, One Trick"""

import os

SENTENCE = "Mom's tomato-and-egg noodles taste like home because the eggs fry until their edges lace, then tomato juice — never water — softens the noodles while she judges your appetite by eye."
MAX_CHARS = 199


def validate(text):
    if not text or not text.strip():
        raise ValueError("entry must not be empty")
    if "\n" in text or "\r" in text or "\t" in text:
        raise ValueError("entry must be a single line without tabs")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry must not contain control characters")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry exceeds {MAX_CHARS} characters")
    if "noodles" not in text:
        raise ValueError("entry must mention the noodles that taste like home")
    return text


def main():
    entry = validate(SENTENCE)
    out_path = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(entry)
    print(entry)


if __name__ == "__main__":
    main()
