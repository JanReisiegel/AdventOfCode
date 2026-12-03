'''File for Solver class'''
from abc import ABC, abstractmethod
from pathlib import Path
import inspect


class DaySolution(ABC):
    '''Solver class'''

    def __init__(self, example: bool = False) -> None:
        '''Initialize the solver with input data.'''
        child_file = Path(inspect.getfile(self.__class__))
        filename = "example.txt" if example else "input.txt"
        self.input_path = child_file.parent / filename

    def read_input(self) -> list[str]:
        '''Read the input data from the file.'''
        lines = []
        with open(self.input_path, "r", encoding="utf-8") as f:
            lines = f.read()
            f.close()
        return lines

    def read_input_as_str_list(self) -> list[str]:
        '''Read the input data from the file as a list of strings.'''
        return self.read_input().splitlines()

    def read_input_as_int_list(self) -> list[int]:
        '''Read the input data from the file as a list of integers.'''
        return [int(line) for line in self.read_input_as_str_list()]

    def read_input_to_mesh(self) -> list[list[str]]:
        '''Read the input data from the file as a mesh.'''
        return [list(line) for line in self.read_input_as_str_list()]

    @abstractmethod
    def part1(self) -> str:
        '''Solve part one of the day's challenge.'''
        pass

    @abstractmethod
    def part2(self) -> str: 
        '''Solve part two of the day's challenge.'''
        pass
