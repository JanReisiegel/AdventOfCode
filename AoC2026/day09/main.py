'''Solution for Advent of Code 2026, Day 9'''

from solver import DaySolution
from day09.helper import deduce_traces, solve_single_loop


PRINT_TIMES = {
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13,
}


class Solution(DaySolution):
    '''Solution for day 9 of Advent of Code 2026.'''
    def __init__(self, example: bool = False) -> None:
        '''Initialize the solution with the input data.'''
        super().__init__(example=example)
        data = self.read_input_as_str_list()
        self.deduced_mesh = deduce_traces(data)

    def part1(self) -> str:
        '''Solve part 1 of day 9.'''
        print_time = 0
        for i, row in enumerate(self.deduced_mesh):
            for j, pipe in enumerate(row):
                position_factor = 1 + i + j*1000
                print_time += position_factor * PRINT_TIMES.get(
                    pipe, 0
                )
        return str(print_time)

    def part2(self) -> str:
        '''Solve part 2 of day 9.'''
        new_mesh = solve_single_loop(self.deduced_mesh)
        if new_mesh is None:
            return str(0)
        print_time = 0
        for i, row in enumerate(new_mesh):
            for j, pipe in enumerate(row):
                position_factor = 1 + i + j*1000
                print_time += position_factor * PRINT_TIMES.get(
                    pipe, 0
                )
        return print_time

