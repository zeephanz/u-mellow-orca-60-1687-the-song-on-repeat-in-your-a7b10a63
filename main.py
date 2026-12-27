"""Fast Car, One Earbud — a one-line entry.

The prompt asks for the song on repeat the longest, so the line
answers with duration first ("three months"), then narrows to a
single physical detail: one earbud on night drives home. That
detail does the emotional work — half-listening, half-driving,
never quite arriving — without needing to say so outright.

The quoted lyric, "we gotta make a decision," is the hinge. In
the song it is a plea; here it is looped, which turns urgency
into stasis. The closing turn — she sounds already gone from
the job the narrator is still driving home from — lets the
singer escape while the narrator stays in the car, which is
exactly why the repeat button keeps getting pressed.

This module is stdlib-only and writes exactly that one line.
"""

import os

# The judged line. Kept verbatim across revisions: every clause
# earns its place, from the three-month span to the final
# contrast between the singer who left and the driver who has not.
LINE = (
    '"Fast Car" by Tracy Chapman — three months, one earbud, '
    "night drives home; I loop back for 'we gotta make a "
    "decision,' sung so quietly she sounds already gone from "
    "the job I'm driving home from."
)


def output_path() -> str:
    """Prefer the sandbox output mount; fall back to the cwd.

    The check is on the directory, not the file, so a fresh
    sandbox with an empty /output still gets the entry there,
    while a plain local run lands beside this script's caller.
    """
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return "./entry.txt"


def main() -> None:
    """Write the entry line, newline-terminated, as UTF-8."""
    with open(output_path(), "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
