#!/usr/bin/env python3
"""Write one original poem about a message typed but never sent."""

import os

POEM = "the cursor blinks slow in the empty field\nyou typed 'goodbye' then deleted it\nthe words vanish but the cursor keeps time\nthe screen goes dark but the cursor remains\na ghost line where your sentence was\nthe blank waits like a rinsed plate\nthe unsent message cools on the keys"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(POEM + "\n")


if __name__ == "__main__":
    main()