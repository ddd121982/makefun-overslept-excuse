"""Entry for the make.fun bounty "The Funniest Excuse You Overslept With".

The joke uses one concrete, familiar experience — dreaming the whole
morning routine — and twists it with office paperwork: the body treats
the dream as a completed task and files it away. No alarm-clock groaning,
no second joke; it lands in a single reading and ends on the filing image.
"""

import os

ENTRY = (
    "I dreamed I was already up, dressed, and at work — "
    "my body filed it under done."
)

assert 1 <= len(ENTRY) <= 120, f"entry must be 1-120 chars, got {len(ENTRY)}"


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        os.makedirs("./output", exist_ok=True)
        path = "./output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
