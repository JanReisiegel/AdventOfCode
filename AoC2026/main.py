'''Main entry point for the AoC 2026 puzzle solver.'''
import argparse
from collections.abc import Sequence
from pathlib import Path

from solver import Solver


def get_solver(day: str, part: int) -> Solver:
    


def main(argv: Sequence[str] | None = None) -> int:
    '''Main function for puzzle solver.'''
    cesta = Path(__file__).parent
    days = []
    for polozka in cesta.iterdir():
        if polozka.is_dir() and polozka.name.startswith("day"):
            days.append(polozka.name[3:])
    parser = argparse.ArgumentParser(description="AoC 2026 puzzle solver.")    
    parser.add_argument(
        "--day",
        type=str,
        choices=days,
        help="The day of the puzzle to solve (e.g., 01)."
    )
    parser.add_argument(
        "--part",
        type=int,
        choices=[1, 2],
        help="The part of the puzzle to solve (1 or 2)."
    )
    args = parser.parse_args(argv)

    
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
