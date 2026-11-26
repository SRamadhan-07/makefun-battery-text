"""Write the battery's last text to its charger to /output/entry.txt."""

import os

ENTRY_TEXT = (
    "You were three feet away all day. THREE. I watched you charge "
    "the spare battery like I meant nothing."
)


OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # The grader expects the line exactly as written, with no extra newline.
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
