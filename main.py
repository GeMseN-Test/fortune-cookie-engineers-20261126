#!/usr/bin/env python3
"""Fortune cookie message for a software engineer (make.fun entry).

Writes the one-line fortune to /output/entry.txt.
The line is the whole entry: a fortune teller speaks in first person,
one concrete engineering detail, the punchline lands on the last words.
"""

import os

LINE = "I see a bug in your future: the one you closed as 'cannot reproduce.' It reproduced."

# The gate requires 1 to 120 characters of UTF-8 text.
# Sweet spot for a one-liner is 55-80% of the limit: this line is 84 chars (70%).
assert 1 <= len(LINE) <= 120, f"line is {len(LINE)} chars, must be 1-120"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
