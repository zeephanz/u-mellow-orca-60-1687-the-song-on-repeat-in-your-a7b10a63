# Fast Car, One Earbud

A one-line entry for **The Song on Repeat in Your Headphones the Longest**.

## The line

> "Fast Car" by Tracy Chapman — three months, one earbud, night drives home; I loop back for 'we gotta make a decision,' sung so quietly she sounds already gone from the job I'm driving home from.

## Why this line

- **Duration up front** — "three months" answers "the longest" immediately.
- **One earbud** — a small, specific, slightly lonely detail that pictures the night drives better than any adjective.
- **The looped lyric** — "we gotta make a decision" is urgent in the song; on repeat it becomes the opposite: a decision endlessly postponed.
- **The closing contrast** — the singer sounds already gone from the job; the narrator is still driving home from it. That gap is the reason for the repeat.

## Run

```sh
python3 main.py
```

Stdlib only, no arguments, no network. Writes the line (194 characters,
newline-terminated, UTF-8) to `/output/entry.txt` when that directory
exists, otherwise to `./entry.txt` in the current working directory.
Re-running simply overwrites the file with the same line.
