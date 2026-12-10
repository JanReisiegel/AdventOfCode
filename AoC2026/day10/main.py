'''Solution for Advent of Code 2026, Day 9'''
from collections import deque
import heapq

from solver import DaySolution


class Solution(DaySolution):
    '''Solution for Advent of Code 2026, Day 9'''
    def __init__(self, example: bool) -> None:
        super().__init__(example)
        self.data = self.split_input()

    def part1(self) -> int:
        '''Solve part 1 of the puzzle'''
        result = 1
        for section in self.data.values():
            result *= self.work_part_1(section)
        return str(result)

    def part2(self) -> int:
        '''Solve part 2 of the puzzle'''
        result = 1
        for section in self.data.values():
            result *= self.work_part_2(section)
        return str(result)

    def split_input(self) -> dict[int, list[str]]:
        '''Split the input into sections based on empty lines.'''
        input_data = self.read_input()
        meshes = input_data.split("\n\n")
        sections = {}
        for i, mesh in enumerate(meshes):
            sections[i] = mesh.splitlines()
        return sections

    def work_part_1(self, section: list[str]) -> int:
        '''Work on part 1 of the puzzle'''
        robots = [
            (r, c)
            for r, row in enumerate(section)
            for c, char in enumerate(row)
            if char == "@"
        ]
        queue = deque([  # nastavím na hodnoty S
            (r, c)
            for r, row in enumerate(section)
            for c, char in enumerate(row)
            if char == "S"
        ])
        come_from = {
            pos: None for pos in queue
        }
        directions = [
            (0, 1, 'L'),
            (1, 0, 'U'),
            (0, -1, 'R'),
            (-1, 0, 'D'),
        ]

        while queue:
            (r, c) = queue.popleft()
            for dr, dc, direction in directions:
                new_r, new_c = r + dr, c + dc
                if (
                    0 <= new_r < len(section)
                    and 0 <= new_c < len(section[0])
                    and (new_r, new_c) not in come_from
                    and section[new_r][new_c] in (".", "@")
                ):
                    come_from[(new_r, new_c)] = ((r, c), direction)
                    queue.append((new_r, new_c))

        result = 0
        for robot in robots:
            if robot not in come_from:
                continue
            path = []
            current = robot
            while come_from[current] is not None:
                current, direction = come_from[current]
                path.append(direction)
            result += len(path)
        return result

    def work_part_2(self, section: list[str]) -> int:
        '''Work on part 2 of the puzzle'''
        robots = set([
            (r, c)
            for r, row in enumerate(section)
            for c, char in enumerate(row)
            if char == "@"
        ])
        shelters = set([  # nastavím na hodnoty S
            (r, c)
            for r, row in enumerate(section)
            for c, char in enumerate(row)
            if char == "S"
        ])
        directions = [
            (0, 1, 'R'),
            (1, 0, 'D'),
            (0, -1, 'L'),
            (-1, 0, 'U'),
        ]
        distances = {pos: 0 for pos in shelters}
        queue = deque(shelters)
        while queue:
            (r, c) = queue.popleft()
            for dr, dc, direction in directions:
                new_r, new_c = r + dr, c + dc
                if (
                    0 <= new_r < len(section)
                    and 0 <= new_c < len(section[0])
                    and (new_r, new_c) not in distances
                    and section[new_r][new_c] != "#"
                ):
                    distances[(new_r, new_c)] = distances[(r, c)] + 1
                    queue.append((new_r, new_c))
        shift = {char: {} for _, _, char in directions}
        for r, c in distances:
            for dr, dc, char in directions:
                new_r, new_c = r + dr, c + dc
                if (
                    0 <= new_r < len(section)
                    and 0 <= new_c < len(section[0])
                    and section[new_r][new_c] != "#"
                ):
                    shift[char][(r, c)] = (new_r, new_c)
                else:
                    shift[char][(r, c)] = (r, c)
        start_state = frozenset(robots)

        def heur(state: frozenset):
            '''Heuristic function for A* search'''
            return max(distances[pos] for pos in state)

        counter = 0
        prior_queue = [(heur(start_state), 0, counter, start_state)]
        come_from = {start_state: None}
        best_go = {start_state: 0}

        while prior_queue:
            _, g, _, current_state = heapq.heappop(prior_queue)

            if current_state.issubset(shelters):
                path = []
                current = current_state
                while come_from[current] is not None:
                    current, direction = come_from[current]
                    path.append(direction)
                return len(path)
            if g > best_go.get(current_state, float("inf")):
                continue

            for direction in ("R", "D", "L", "U"):
                shift_table = shift[direction]
                new_state = frozenset(
                    shift_table[pos] for pos in current_state
                )
                new_g = g + 1
                if new_g < best_go.get(new_state, float("inf")):
                    best_go[new_state] = new_g
                    come_from[new_state] = (current_state, direction)
                    counter += 1
                    new_f = new_g + heur(new_state)
                    heapq.heappush(
                        prior_queue,
                        (new_f, new_g, counter, new_state)
                    )
        return 0
