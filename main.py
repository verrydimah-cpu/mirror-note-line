"""Print one short bathroom-mirror note and write it to /output/entry.txt."""

import os

NOTE = (
    "Morning, love. Hot water and the good towel are yours; "
    "the damp towel and I are in a committed relationship now."
)


def main() -> None:
    print(NOTE)
    output_dir = "/output"
    if os.path.isdir(output_dir):
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(NOTE)


if __name__ == "__main__":
    main()
