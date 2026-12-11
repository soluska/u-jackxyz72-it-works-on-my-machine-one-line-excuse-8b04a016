"""Write the one-line excuse to /output/entry.txt."""

import os

LINE = (
    "It works on my machine, so we shipped my laptop to production — "
    "flawless until IT reclaimed it at 3:07 a.m. for a mandatory update, "
    "and production went with it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
