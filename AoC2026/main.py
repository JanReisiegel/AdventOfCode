'''Main entry point for the AoC 2026 puzzle solver.'''
import argparse
from collections.abc import Sequence
import importlib
from pathlib import Path
from solver import DaySolution


def run_solver(day: int, part: int | None, example: bool) -> None:
    '''Run the solver for the specified day and part.'''
    print(f"Running solver for day {day}, part {part}, example={example}")
    module_name = f"day{day:02d}.main"

    print(f"Importing module: {module_name}")

    try:
        module = importlib.import_module(module_name)
    except ModuleNotFoundError as error:
        if error.name not in (module_name, module_name.split(".")[0]):
            raise
        print(f"Module for day {day} not found.")
        return

    solution_cls = getattr(module, "Solution", None)
    if solution_cls is None or not issubclass(solution_cls, DaySolution):
        raise TypeError(
            f"{module_name}.Solution must be a subclass of DaySolution."
            )

    solution: DaySolution = solution_cls(example=example)

    if part in (None, 1):
        print(f"Day {day:02d} - Part 1:", solution.part1())

    if part in (None, 2):
        print(f"Day {day:02d} - Part 2:", solution.part2())


def main(argv: Sequence[str] | None = None) -> int:
    '''Main function for puzzle solver.'''
    cesta = Path(__file__).parent
    days = []
    for polozka in cesta.iterdir():
        if polozka.is_dir() and polozka.name.startswith("day"):
            days.append(int(polozka.name[3:]))
    parser = argparse.ArgumentParser(description="AoC 2026 puzzle solver.")
    parser.add_argument(
        "--day",
        type=int,
        choices=days,
        help="The day of the puzzle to solve (e.g., 01)."
    )
    parser.add_argument(
        "--part",
        type=int,
        choices=[1, 2],
        help="The part of the puzzle to solve (1 or 2)."
    )
    parser.add_argument(
        "-e",
        "--example",
        action="store_true",
        help="Use example input instead of the real input."
    )
    args = parser.parse_args(argv)

    run_solver(args.day, args.part, args.example)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
