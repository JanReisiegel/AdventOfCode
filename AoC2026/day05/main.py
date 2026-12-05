'''Solution for Day 5 of the Advent of Code 2026 '''


from collections import deque
import re
from solver import DaySolution


class Solution(DaySolution):
    '''Solution for Day 5 of the Advent of Code 2026 '''
    def __init__(self, example: bool = False) -> None:
        '''Initialize the solver with input data.'''
        super().__init__(example=example)
        self.data = self.read_input()
        self.buttons = re.findall(r"\[([^\]]+)\]", self.data)

    def part1(self) -> str:
        '''Solve part one of the day's challenge.'''
        reachable = {0}
        queue = deque([(0, 0)])
        visited = {(0, 0)}

        while queue:
            value, presses = queue.popleft()
            if presses == 3:
                continue
            for button in self.buttons:
                nxt = self.press_button(value, button)
                reachable.add(nxt)
                state = (nxt, presses + 1)
                if state not in visited:
                    visited.add(state)
                    queue.append(state)
        return sum(reachable)

    def part2(self) -> str:
        '''Solve part two of the day's challenge.'''
        visited = {0}
        queue = deque([0])

        while queue:
            value = queue.popleft()
            for button in self.buttons:
                nxt = self.press_button2(value, button)
                if nxt not in visited:
                    visited.add(nxt)
                    queue.append(nxt)
        return sum(visited)

    def press_button(self, value: int, button: str) -> int:
        '''Press a button and return the new value.'''
        if button == "oct":
            return int(f"{value:o}")
        if button == "bksp":
            s = str(value)[:-1]
            return int(s) if s else 0
        if "->" in button:
            a, b = button.split("->")
            return int(str(value).replace(a, b))
        if button.startswith("*"):
            return value * int(button[1:])
        if button.startswith("/"):
            return value // int(button[1:])
        return int(button) if value == 0 else int(str(value) + button)

    def press_button2(self, value: int, button: str) -> int:
        '''Press a button and return the new value.'''
        nxt = self.press_button(value, button)
        return nxt if nxt <= 9999 else value
