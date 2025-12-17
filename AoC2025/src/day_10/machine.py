'''Class for the machine used in Day 10.'''
import re
from collections import deque


class Machine:
    '''Class for the machine used in Day 10.'''

    def __init__(self, line: str) -> None:
        temp_patern = re.match(r"^\[(\.?[\.#]+\.?)\]", line).group(1)
        self.light_pattern = [1 if char == '#' else 0 for char in temp_patern]
        n = len(self.light_pattern)
        self.instructions = []
        temp_instructions = re.findall(r"\((.*?)\)", line)
        for instr in temp_instructions:
            parts = [int(i.strip()) for i in instr.split(',') if i.strip()]
            button = [0]*n
            for i in parts:
                button[i] = 1 if 0 <= i < n else 0
            self.instructions.append(button)
        joltage_parts = re.findall(r"\{([^\}]+)\}", line)[0].split(',')
        self.joltage = [int(j) for j in joltage_parts]

    def split_part_1(self) -> int:
        '''Splits the machine for part 1.'''
        patern_length = len(self.light_pattern)
        buttons_count = len(self.instructions)
        target_mask = sum(
            self.light_pattern[i] << i for i in range(patern_length))
        # Převedení tlačítek na bitové masky (XOR efekt)
        button_masks = [sum(
            self.instructions[j][i] << i for i in range(patern_length))
              for j in range(buttons_count)]
        queue = deque([(0, 0, -1)])
        visited = {0: 0}

        while queue:
            current_mask, presses, last_button_idx = queue.popleft()
            if current_mask == target_mask:
                return presses
            for i in range(buttons_count):
                next_mask = current_mask ^ button_masks[i]
                next_presses = presses + 1

                if next_mask not in visited or \
                        next_presses < visited[next_mask]:
                    visited[next_mask] = next_presses
                    queue.append((next_mask, next_presses, i))
        return -1  # Pokud není možné dosáhnout cílového vzoru
