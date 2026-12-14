"""Entry for the make.fun bounty "The Funniest Excuse You Overslept With".

Choice: one concrete experience (dreaming the whole morning routine),
twisted with office paperwork — the body files the dream as done.
No alarm-clock groaning, no second joke; it ends on the filing image.
"""

import os

ENTRY = (
    "I dreamed I was already up, dressed, and at work — "
    "my body filed it under done."
)

assert 1 <= len(ENTRY) <= 120, f"entry must be 1-120 chars, got {len(ENTRY)}"
assert "\n" not in ENTRY and ENTRY == ENTRY.strip(), "entry must be one trimmed line"
assert ENTRY.endswith("."), "entry must end with a full stop"
assert len(ENTRY.split()) <= 20, f"entry too wordy: {len(ENTRY.split())} words"


def main() -> None:
    # Prefer the platform output dir; fall back to ./output only on OSError,
    # and surface the error if neither location is writable.
    last_error: OSError | None = None
    for directory in ("/output", "./output"):
        try:
            os.makedirs(directory, exist_ok=True)
            with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(ENTRY + "\n")
            break
        except OSError as exc:
            last_error = exc
    else:
        raise last_error  # type: ignore[misc]
    print(ENTRY)


if __name__ == "__main__":
    main()
