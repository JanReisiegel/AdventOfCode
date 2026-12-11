'''Solution for Advent of Code 2026, Day 11: "Sprawling Warehouse"'''
from collections import deque

from solver import DaySolution


class Solution(DaySolution):
    '''Solution for day 11 of Advent of Code 2026.'''
    def __init__(self, example: bool = False) -> None:
        '''Initialize the solution with the input data.'''
        super().__init__(example=example)
        self.instructions = self.read_input_as_str_list()

    def part1(self) -> str:
        '''Solve part 1 of day 11.'''
        acc = 2026
        result = self.base_worker_part_1(acc)
        return result

    def part2(self) -> str:
        '''Solve part 2 of day 11.'''
        reversed_instructions = deque(reversed(self.instructions))
        starts = self.find_start(2026, reversed_instructions)
        return str(sum(high - low + 1 for low, high in starts))

    def base_worker_part_1(self, acc: int) -> int:
        '''Recursively process the instructions to find the accumulator value.'''
        for instruction in self.instructions:
            parts = instruction.split(' ')
            if "if" in instruction:
                if self.condition(parts, acc):
                    acc = self.execute_insturction(parts, acc)
            else:
                acc = self.execute_insturction(parts, acc)
        return acc

    def condition(self, line: list[str], acc: int) -> bool:
        '''Evaluate the condition in the instruction line.'''
        if_pos = line.index('if')
        con_parts = line[if_pos + 1:]
        left = int(con_parts[0]) if con_parts[0] != "acc" else acc
        right = int(con_parts[2]) if con_parts[2] != "acc" else acc
        condition = False
        match con_parts[1]:
            case '>':
                condition = left > right
            case '<':
                condition = left < right
            case '>=':
                condition = left >= right
            case '<=':
                condition = left <= right
            case '==':
                condition = left == right
            case '!=':
                condition = left != right
            case _:
                raise ValueError(f"Unknown operator: {con_parts[1]}")
        return condition

    def execute_insturction(self, line: list[str], acc: int) -> int:
        '''
        Execute the instruction in the line and return
        the new accumulator value.'''
        # Example line: ['b', 'inc', '5', 'if', 'a', '>', '1']
        result = 0
        left = int(line[2]) if line[2] != "acc" else acc
        right = int(line[4]) if line[4] != "acc" else acc
        match line[3]:
            case '+':
                result = left + right
            case '-':
                result = left - right
            case _:
                raise ValueError(f"Unknown operator: {line[3]}")
        return result

    def execute_insturction_part2(self, line: list[str], acc: int) -> int:
        '''Return the accumulator value before this instruction was applied.'''
        match line[3]:
            case '+':
                return acc - int(line[4])
            case '-':
                return int(line[2]) - acc
            case _:
                raise ValueError(f"Unknown operator: {line[3]}")

    @staticmethod
    def _condition_ranges(line: list[str]) -> list[tuple[int | None, int | None]]:
        '''Return inclusive accumulator ranges for which a condition is true.'''
        left, operator, right = line
        if left == "acc" and right == "acc":
            result = {
                '>': False, '<': False, '>=': True,
                '<=': True, '==': True, '!=': False,
            }[operator]
            return [(None, None)] if result else []
        if left != "acc" and right != "acc":
            left_value, right_value = int(left), int(right)
            result = {
                '>': left_value > right_value,
                '<': left_value < right_value,
                '>=': left_value >= right_value,
                '<=': left_value <= right_value,
                '==': left_value == right_value,
                '!=': left_value != right_value,
            }[operator]
            return [(None, None)] if result else []

        if left == "acc":
            threshold, normalized_operator = int(right), operator
        else:
            threshold = int(left)
            normalized_operator = {
                '>': '<', '<': '>', '>=': '<=', '<=': '>=',
                '==': '==', '!=': '!=',
            }[operator]

        return {
            '>': [(threshold + 1, None)],
            '<': [(None, threshold - 1)],
            '>=': [(threshold, None)],
            '<=': [(None, threshold)],
            '==': [(threshold, threshold)],
            '!=': [(None, threshold - 1), (threshold + 1, None)],
        }[normalized_operator]

    @staticmethod
    def _intersect_ranges(
        left: tuple[int, int],
        right: tuple[int | None, int | None],
    ) -> tuple[int, int] | None:
        '''Return the overlap of a finite range and a possibly unbounded range.'''
        low = left[0] if right[0] is None else max(left[0], right[0])
        high = left[1] if right[1] is None else min(left[1], right[1])
        if low > high:
            return None
        return low, high

    @classmethod
    def _subtract_ranges(
        cls,
        interval: tuple[int, int],
        excluded_ranges: list[tuple[int | None, int | None]],
    ) -> list[tuple[int, int]]:
        '''Return the parts of a finite range not covered by excluded ranges.'''
        remaining = [interval]
        for excluded in excluded_ranges:
            next_remaining = []
            for low, high in remaining:
                overlap = cls._intersect_ranges((low, high), excluded)
                if overlap is None:
                    next_remaining.append((low, high))
                    continue
                overlap_low, overlap_high = overlap
                if low < overlap_low:
                    next_remaining.append((low, overlap_low - 1))
                if overlap_high < high:
                    next_remaining.append((overlap_high + 1, high))
            remaining = next_remaining
        return remaining

    @staticmethod
    def _merge_ranges(ranges: list[tuple[int, int]]) -> list[tuple[int, int]]:
        '''Merge overlapping or adjacent finite ranges.'''
        merged: list[tuple[int, int]] = []
        for low, high in sorted(ranges):
            if merged and low <= merged[-1][1] + 1:
                previous_low, previous_high = merged[-1]
                merged[-1] = (previous_low, max(previous_high, high))
            else:
                merged.append((low, high))
        return merged

    def find_start(
        self,
        acc: int,
        instructions: deque[str],
    ) -> list[tuple[int, int]]:
        '''Find all starting values that lead to the requested accumulator.'''
        possible_starts = [(acc, acc)]
        while instructions:
            parts = instructions.popleft().split()
            is_conditional = 'if' in parts
            condition_ranges = (
                self._condition_ranges(parts[parts.index('if') + 1:])
                if is_conditional else []
            )
            previous_starts = []
            for low, high in possible_starts:
                if is_conditional:
                    previous_starts.extend(
                        self._subtract_ranges((low, high), condition_ranges)
                    )

                previous_values = (
                    self.execute_insturction_part2(parts, low),
                    self.execute_insturction_part2(parts, high),
                )
                previous_range = (min(previous_values), max(previous_values))
                if is_conditional:
                    previous_starts.extend(
                        overlap
                        for condition_range in condition_ranges
                        if (overlap := self._intersect_ranges(
                            previous_range, condition_range
                        )) is not None
                    )
                else:
                    previous_starts.append(previous_range)
            possible_starts = self._merge_ranges(previous_starts)
        return possible_starts
