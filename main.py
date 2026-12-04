#!/usr/bin/env python3
"""The Headline From Crypto's Last Day.

Writes a single newspaper headline from crypto's last day — one line,
no explanation — to /output/entry.txt.
"""

import os

HEADLINE = "Crypto Dead at 17 \u2014 Survived by 40,000 Worthless Coins and One Man Still Saying 'Buy the Dip'"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(HEADLINE)


if __name__ == "__main__":
    main()
