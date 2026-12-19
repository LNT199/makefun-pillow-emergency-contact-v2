"""A pillow explains why its owner was late."""

import os
from pathlib import Path

ENTRY = (
    "He whispered 'don't let me go to work' at 2 a.m. three nights running. "
    "I obeyed. His boss just called me his emergency contact."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        target = Path(output_dir) / "entry.txt"
    else:
        target = Path("/output/entry.txt")

    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
