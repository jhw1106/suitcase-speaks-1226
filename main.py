"""Write one line spoken by a suitcase (<=160 chars) to /output/entry.txt."""

import os

LINE = (
    "You sat on me to close me, dragged me over cobblestones, then left me "
    "unopened by the door for a week — I still smell like your wet swimsuit."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
