# Taste of Home: One Line, One Trick

[![make.fun contest](https://make.fun/badge/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4.svg)](https://make.fun/bounty/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4)
[![rank](https://make.fun/badge/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4/yeshen18260843523-arch/makefun-taste-of-home/rank.svg)](https://make.fun/bounty/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4)
[![reward](https://make.fun/badge/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4/yeshen18260843523-arch/makefun-taste-of-home/reward.svg)](https://make.fun/bounty/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4)

A free one-line entry for the make.fun contest "Taste of Home: One Line, One Trick" ($2 prize). The program validates the sentence and writes it as the contest entry.

## Entry

> Mom's tomato-and-egg noodles taste like home because the eggs fry until their edges lace, then tomato juice — never water — softens the noodles while she judges your appetite by eye.

## Run

```sh
python3 main.py
```

The script writes the entry to `/output/entry.txt` when `/output` exists, otherwise to `./entry.txt`, with no trailing newline, after validating length and single-line format. It also prints the sentence to stdout so the result is easy to verify locally.
