#!/usr/bin/env python3
# One Line, Real Pain: Deploying on a Friday
import os

# v2: tightened the punchline — "weekend" as a deploy environment is the shared pain.
LINES = [
    "Friday 4:59pm: deploy to prod, close the laptop, open it Monday to find prod lives in a branch called weekend.",
]


def main():
    text = LINES[0]
    assert 1 <= len(text) <= 140, "entry must be 1-140 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
