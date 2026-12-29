"""The song on repeat in your headphones the longest."""

import os

LINE = (
    "'Dreams' by Fleetwood Mac - all rainy November on night buses I "
    "restarted it before the last chorus, just to hear that bassline "
    "walk me home again."
)


OUTPUT = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE and LINE.endswith(".")
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    with open(OUTPUT, encoding="utf-8") as fh:
        assert fh.read() == LINE + "\n"


if __name__ == "__main__":
    main()
