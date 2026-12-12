import argparse
import importlib

from aoc.curate import read_input


def main():
    parser = argparse.ArgumentParser(prog="aoc", description="Run a day's solution.")
    parser.add_argument("year", type=int)
    parser.add_argument("day", type=int)
    args = parser.parse_args()

    solution = importlib.import_module(f"aoc.y{args.year}.d{args.day:02}")
    text = read_input(args.day, args.year)

    for label, name in (("Part one", "part_one"), ("Part two", "part_two")):
        part = getattr(solution, name, None)
        if part is not None:
            print(f"{label}: {part(text)}")
