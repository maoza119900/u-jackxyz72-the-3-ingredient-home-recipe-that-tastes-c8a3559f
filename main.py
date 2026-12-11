#!/usr/bin/env python3
"""The 3-Ingredient Home Recipe That Tastes Expensive.

Prints exactly one line: a cheap three-ingredient recipe (cabbage,
butter, egg) whose one trick -- a ripping-hot dry pan and patience --
makes it taste like a restaurant plate. Deterministic: no arguments,
no network, no randomness, the same line on every run.
"""

LINE = (
    "Sear cabbage wedges untouched in a ripping-hot dry pan until "
    "blackened at the edges, baste in brown butter, crown with a jammy "
    "fried egg: sweet, nutty, silky."
)


def main():
    print(LINE)


if __name__ == "__main__":
    main()
