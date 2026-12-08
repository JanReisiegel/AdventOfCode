'''Solution for Advent of Code 2026, Day 8'''
import math

from solver import DaySolution


class Solution(DaySolution):
    '''Solution for day 8 of Advent of Code 2026.'''
    def __init__(self, example: bool = False) -> None:
        '''Initialize the solution with the input data.'''
        super().__init__(example=example)
        data = self.read_input_as_str_list()
        self.seed = str(data[0].split(' ')[1])
        self.start_pos = int(data[1].split(' ')[2])
        self.length = int(data[2].split(' ')[2])

    def part1(self) -> str:
        '''Solve part 1 of day 8.'''
        password = self.worker(self.start_pos, self.length)
        return password

    def part2(self) -> str:
        '''Solve part 2 of day 8.'''
        print("Working....")
        password = self.worker2(
            self.start_pos + 100000000000000,
            self.length
            )
        return password

    def worker(self, start_pos: int, length: int) -> str:
        '''Worker function to generate the word based on the seed.'''
        word = self.seed
        needed_length = length + start_pos
        position = 0
        step = 1
        while len(word) < needed_length:
            suffix = word[position:position + step]
            word = word + suffix[::-1]
            position += 1
            step += 1
        return word[start_pos-1:start_pos-1 + length]

    def worker2(self, start_pos: int, length: int) -> str:
        """Vygeneruje podřetězec
        v čase O(length*log(log(start_pos))) a paměti O(1)."""
        seed = self.seed
        seed_len = len(seed)

        if seed_len < 2:
            raise ValueError("Seed musí mít délku alespoň 2 znaky.")

        def char_at(p: int) -> str:
            while p >= seed_len:
                # Najdeme krok k, ve kterém vznikl index p:
                # seed_len + k*(k-1)//2 <= p < seed_len + k*(k+1)//2
                offset = p - seed_len
                k = (1 + math.isqrt(1 + 8 * offset)) // 2
                block_start = seed_len + (k * (k - 1)) // 2
                # Zrcadlové mapování zpět do úseku W[k-1 : 2k-1]
                p = block_start + 2 * k - 2 - p
            return seed[p]

        first_idx = start_pos - 1
        return "".join(char_at(first_idx + i) for i in range(length))
