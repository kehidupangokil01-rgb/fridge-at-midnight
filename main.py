#!/usr/bin/env python3
"""Entry program for the Fridge at Midnight bounty."""

import os

ENTRY = "I opened the fridge at 12:17 for one grape and found Maya's cake labeled 'DO NOT TOUCH' under the light like evidence, so I ate a slice standing barefoot on the cold tile and left the grape beside the knife to frame a healthier man."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
