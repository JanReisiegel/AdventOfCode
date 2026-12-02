'''Solution for Day 2 of the Advent of Code 2026 '''

from solver import DaySolution


class Solution(DaySolution):
    '''Solution for Day 2 of the Advent of Code 2026 '''
    def __init__(self, example: bool = False) -> None:
        '''Initialize the solver with input data.'''
        super().__init__(example=example)
        self.data = self.read_input()
        self.data_dict = self.rearange_data()
        self.r_data = self.get_char_sequence()

    def part1(self) -> str:
        '''Solve part one of the day's challenge.'''
        waypoints = "roygbv"
        distance = 0
        w_index, w_letter = 1, waypoints[1]
        for position in self.data:
            while True:
                if position == w_letter:
                    w_index += 1
                    if w_index >= len(waypoints):
                        w_index = 0
                    w_letter = waypoints[w_index]
                    distance += 1
                    break
                else:
                    w_index += 1
                    if w_index >= len(waypoints):
                        w_index = 0
                    w_letter = waypoints[w_index]
                    distance += 1
        return str(distance)

    def part2(self) -> str:
        '''Solve part two of the day's challenge.'''
        waypoint = "roygbv"
        w_index, w_letter = 0, waypoint[0]
        distance = 0
        print(self.r_data)
        for letter in self.r_data:
            if letter == w_letter:
                distance += self.data_dict[letter]*6
            else:
                index = waypoint.index(letter)
                distance += (len(waypoint) + index - w_index) % len(waypoint)
                distance += (self.data_dict[letter]-1)*6
                w_index = index
        return str(distance)

    def rearange_data(self) -> dict[str, int]:
        '''
        Rearrange the data into a dictionary of waypoints
        and their positions.
        '''
        rearanged_data = {}
        for position in self.data:
            if position in rearanged_data:
                rearanged_data[position] += 1
            else:
                rearanged_data[position] = 1
        return rearanged_data

    def get_char_sequence(self) -> list[str]:
        '''Get the next character in the sort key.'''
        result = []
        sort_key = {
            'r': ['o', 'y', 'g', 'b', 'v'],
            'o': ['y', 'g', 'b', 'v', 'r'],
            'y': ['g', 'b', 'v', 'r', 'o'],
            'g': ['b', 'v', 'r', 'o', 'y'],
            'b': ['v', 'r', 'o', 'y', 'g'],
            'v': ['r', 'o', 'y', 'g', 'b'],
        }
        sort_keys = list(sort_key.keys())
        print(f"sort_keys: {sort_keys}")
        char = sort_keys[0]
        
        

        print(f"result: {result}")
        return result
