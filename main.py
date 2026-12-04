#!/usr/bin/env python3
"""The Headline From Crypto's Last Day.

Writes a single newspaper headline from crypto's last day — one line,
no explanation, no trailing newline — to /output/entry.txt.

The entry is deliberately minimal: the whole submission is the one
headline below, written verbatim as UTF-8 text.
"""

import os

HEADLINE = "Crypto Dead at 17 \u2014 Survived by 40,000 Worthless Coins and One Man Still Saying 'Buy the Dip'"


def main():
    # The headline is the entire entry: guard its shape before writing.
    assert 1 <= len(HEADLINE) <= 200 and HEADLINE.strip()
    output_path = os.path.join("/output", "entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as out_file:
        out_file.write(HEADLINE)


if __name__ == "__main__":
    main()
