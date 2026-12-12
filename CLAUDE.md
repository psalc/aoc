# Advent of Code

Solutions in Python, managed with `uv`. This repo is for practising writing Python by hand.

## Don't write puzzle logic

The author writes all solving logic themselves. Don't write, complete, fix or suggest the
code that solves a puzzle, even in a new day's file. Setup, the runner, file layout and
tooling are fine to help with.

## Layout

```
inputs/<year>/<DD>.txt      puzzle inputs (gitignored)
src/aoc/cli.py              the runner
src/aoc/curate.py           read_input()
src/aoc/y<year>/d<DD>.py    one file per day
src/aoc/y<year>/d<DD>_*.py  extra modules for that day
```

`<DD>` is the zero-padded day: `01`, `02`, ... `25`.

## Set up a new day

1. Create `src/aoc/y<year>/d<DD>.py` with these stubs:

   ```python
   def part_one(text: str):
       raise NotImplementedError


   # def part_two(text: str):
   #     raise NotImplementedError
   ```

   Uncomment `part_two` when starting it. The runner skips a part that isn't defined.
2. For a new year, also create an empty `src/aoc/y<year>/__init__.py`.
3. Save the puzzle input as `inputs/<year>/<DD>.txt`.

`text` is the input file's contents, unstripped. Each part returns its answer and doesn't
read files or print the result.

Import a helper module by its full path, for example
`from aoc.y2015.d06_light_grid import LightGrid`.

## Run a day

```
uv run aoc <year> <day>
```

For example, `uv run aoc 2015 6`. The day needs no zero padding here. This runs every part
that's defined and prints each answer.

## Dependencies

Add third-party packages with `uv add <package>`.

## Puzzle content

Don't commit puzzle inputs or puzzle descriptions; the Advent of Code author asks people not
to. `.gitignore` excludes all `*.txt` files.
