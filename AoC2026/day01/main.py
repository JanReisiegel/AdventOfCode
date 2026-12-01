'''Solution for Day 1 of the Advent of Code 2026 '''

import math
from solver import DaySolution


class Solution(DaySolution):
    '''Solution for Day 1 of the Advent of Code 2026 '''
    def __init__(self, example: bool = False) -> None:
        '''Initialize the solver with input data.'''
        super().__init__(example=example)
        data = self.read_input_as_int_list()
        self.numbers = {}
        for number in data:
            if number in self.numbers:
                self.numbers[number] += 1
            else:
                self.numbers[number] = 1

    def part1(self) -> int:
        '''Solve part one of the day's challenge.'''
        return self.work(reverse=True)

    def part2(self) -> int:
        '''Solve part two of the day's challenge.'''
        return self.work(reverse=False)

    def work(self, reverse: bool) -> int:
        '''Solve part one of the day's challenge.'''
        sorted_numbers = sorted(self.numbers,
                                key=lambda x: self.numbers[x],
                                reverse=reverse)[:3]
        return math.prod(sorted_numbers)
