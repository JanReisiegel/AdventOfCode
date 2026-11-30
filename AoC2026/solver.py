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

    def read_input(self) -> str[]:
        '''Read the input data from the file.'''
        input = []
        with open(self.input_path, "r", encoding="utf-8") as f:
            input = f.read().splitlines()
            f.close()
        return input

    @abstractmethod
    def part1(self) -> str:
        '''Solve part one of the day's challenge.'''
        pass

    @abstractmethod
    def part2(self) -> str: 
        '''Solve part two of the day's challenge.'''
        pass
