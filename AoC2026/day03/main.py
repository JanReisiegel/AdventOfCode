'''
Advent of Code 2026 - Day 3
'''

from solver import DaySolution


class Solution(DaySolution):
    '''Solution for Day 3 of the Advent of Code 2026 '''
    def __init__(self, example: bool = False) -> None:
        '''Initialize the solver with input data.'''
        super().__init__(example=example)
        self.data = self.read_input_to_mesh()

    def part1(self) -> str:
        '''Solve part one of the day's challenge.'''
        count = 0
        rows = len(self.data)
        cols = len(self.data[0]) if rows > 0 else 0
        for i, line in enumerate(self.data):
            for j, char in enumerate(line):
                max_d = min(rows - i, cols - j)
                for d in range(1, max_d):
                    if (
                        char
                        == self.data[i + d][j + d]
                        == self.data[i + d][j]
                        == self.data[i][j + d]
                        == '#'
                    ):
                        count += 1
        return str(count)

    def part2(self) -> str:
        '''Solve part two of the day's challenge.'''
        points = {
            (i, j)
            for i, line in enumerate(self.data)
            for j, char in enumerate(line)
            if char == '#'
        }
        point_list = list(points)
        count = 0
        for i, char_i in enumerate(point_list):
            i1, j1 = char_i
            for j, char_j in enumerate(point_list[i + 1:]):
                i2, j2 = char_j
                di = i2 - i1
                dj = j2 - j1
                if (
                    (i1 - dj, j1 + di) in points
                    and (i2 - dj, j2 + di) in points
                ):
                    count += 1
                if (
                    (i1 + dj, j1 - di) in points
                    and (i2 + dj, j2 - di) in points
                ):
                    count += 1
        count //= 4  # Each square is counted twice
        return str(count)
