'''Advent of Code 2026 - Day 4'''

from matplotlib import text

from solver import DaySolution
import re


class Solution(DaySolution):
    '''Solution for Day 4 of the Advent of Code 2026 '''
    def __init__(self, example: bool = False) -> None:
        '''Initialize the solver with input data.'''
        super().__init__(example=example)
        self.data = self.read_input_as_str_list()

    def part1(self) -> str:
        '''Solve part one of the day's challenge.'''
        count = 0
        for line in self.data:
            count += self.line_printer(line)
        return str(count)

    def part2(self) -> str:
        '''Solve part two of the day's challenge.'''
        line = "".join(self.data)
        count = self.line_printer(line)
        return count

    def line_printer(self, line: str) -> int:
        '''Print a line of input data.'''
        zasobnik = []
        n = len(line)
        for p in range(n):
            koren = []
            platna_perioda = True
            for offset in range(p):
                znaky = line[offset::p]
                konkretni = {z for z in znaky if z != "?"}
                if len(konkretni) > 1:
                    platna_perioda = False
                    break
                elif len(konkretni) == 1:
                    # Shoda – doplníme konkrétní znak místo případných otazníků
                    koren.append(konkretni.pop())
                else:
                    # Všechny výskyty na této pozici byly '?'
                    koren.append("?")
            if platna_perioda:
                vysledek = ''.join(koren)
                if vysledek not in zasobnik and len(vysledek) != 0:
                    zasobnik.append(vysledek)
        if len(zasobnik) == 0:
            return len(line)
        zasobnik.sort(key=lambda x: len(x))
        return len(zasobnik[0])
