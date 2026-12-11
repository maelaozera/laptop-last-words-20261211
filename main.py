#!/usr/bin/env python3
"""Laptop Last Words — entry for make.fun bounty
u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658.

Writes one line, 1-120 characters: the funniest thing a laptop
says as it dies at 1% battery with a flickering screen.
"""

import os

OUTPUT_PATH = "/output/entry.txt"


def main():
    # The line: a dying laptop's last words, spoken in its own voice.
    # The "47 tabs" detail is what makes it unmistakably a laptop
    # saying goodbye, not a generic human — short, resigned, funny.
    line = "I have 1% left. Tell my 47 tabs I loved them."
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
