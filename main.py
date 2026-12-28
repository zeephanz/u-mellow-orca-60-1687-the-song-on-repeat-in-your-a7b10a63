"""One-line entry: writes the line to /output/entry.txt."""

import os

OUTPUT = "/output/entry.txt"

LINE = "'Vienna' by Billy Joel — 'slow down, you crazy child' on repeat all deadline week, a stranger in my headphones parenting me better than I do."


def main() -> None:
    assert LINE.strip() == LINE and "\n" not in LINE and len(LINE) <= 200
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    with open(OUTPUT, encoding="utf-8") as f:
        assert f.read() == LINE + "\n"


if __name__ == "__main__":
    main()
