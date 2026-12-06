'''Solution for Day 6 of the Advent of Code 2026'''
from solver import DaySolution


class Solution(DaySolution):
    '''Solution for Day 6 of the Advent of Code 2026'''
    def __init__(self, example: bool = False) -> None:
        '''Initialize the solver with input data.'''
        super().__init__(example=example)
        self.example = example
        self.data = self.split_data()

    def split_data(self) -> dict[str, set[str]]:
        '''Split the input data into a dictionary of lists of integers.'''
        data = self.read_input_as_str_list()
        result = {}
        for line in data:
            line_args = line.split("-")
            light_id = line_args[0]
            connected_ids = [x for x in line_args[1].split(",")]
            exist = False
            if light_id not in result:
                result[light_id] = set([id for id in connected_ids])
            else:
                exist = True
            for l_id in connected_ids:
                if exist:
                    result[light_id].add(l_id)
                if l_id not in result:
                    result[l_id] = set([light_id])
                result[l_id].add(light_id)
        return result

    def part1(self) -> str:
        '''Solve part one of the day's challenge.'''
        grid = self.data.copy()
        while len(grid) > 1:
            edges = {k: v for k, v in grid.items() if len(v) < 4}
            for k, v in edges.items():
                for l_id in v:
                    if l_id in grid:
                        grid[l_id].remove(k)
                del grid[k]

        print(grid)
        return str(0)

    def part2(self) -> str:
        '''Solve part two of the day's challenge.'''
        matrix = self.dict_to_matrix(self.data)
        number = str(7 if self.example else 2026) 
        coords = self.get_real_coords(matrix, number)
        print(coords)
        return str(0)

    def dict_to_matrix(self, data: dict[str, set[str]]) -> list[list[str]]:
        '''Convert a dictionary of lists of integers to a matrix.'''
        corner = next(k for k, v in data.items() if len(v) == 2)
        right_nb, down_nb = list(data[corner])

        grid: dict[tuple[int, int], str] = {
            (0, 0): corner,
            (0, 1): right_nb,
            (1, 0): down_nb,
        }
        used = {corner, right_nb, down_nb}

        # 3. Vyplnění prvního řádku (r = 0) – jedeme doprava, dokud nenarazíme na další roh
        c = 1
        while len(data[grid[(0, c)]]) > 2:
            curr = grid[(0, c)]
            # Hledáme souseda na okraji (stupeň 2 nebo 3), kterého jsme ještě nepoužili
            nxt = next(n for n in data[curr] if n not in used and len(data[n]) <= 3)
            c += 1
            grid[(0, c)] = nxt
            used.add(nxt)
        cols = c + 1

        # 4. Vyplnění prvního sloupce (c = 0) – jedeme dolů, dokud nenarazíme na další roh
        r = 1
        while len(data[grid[(r, 0)]]) > 2:
            curr = grid[(r, 0)]
            nxt = next(n for n in data[curr] if n not in used and len(data[n]) <= 3)
            r += 1
            grid[(r, 0)] = nxt
            used.add(nxt)
        rows = r + 1

        # 5. Vyplnění zbytku matice po řádcích
        # Prvek na (r, c) je jediný nepoužitý společný soused prvku nad ním (r-1, c) a vlevo (r, c-1)
        for r in range(1, rows):
            for c in range(1, cols):
                top = grid[(r - 1, c)]
                left = grid[(r, c - 1)]
                node = ((data[top] & data[left]) - used).pop()
                grid[(r, c)] = node
                used.add(node)
        return [[grid[(r, c)] for c in range(cols)] for r in range(rows)]

    def get_real_coords(
            self,
            matrix: list[list[str]],
            number: str
            ) -> tuple[int, int]:
        '''Get the real coordinates of a point in the matrix.'''
        grid = {
            matrix[r][c]: (r, c)
            for r in range(len(matrix))
            for c in range(len(matrix[0]))
        }
        ids = [1, 2, 3]
        (r1, c1), (r2, c2), (r3, c3) = [grid[str(i)] for i in ids]
        if self.example:
            (x1, y1), (x2, y2), (x3, y3) = (11, 20), (10, 22), (12, 20)
        else:
            (x1, y1), (x2, y2), (x3, y3) = (47, 30), (29, 59), (56, 35)

        det = (r1 - r3) * (c2 - c3) - (r2 - r3) * (c1 - c3)
        a = ((x1 - x3) * (c2 - c3) - (x2 - x3) * (c1 - c3)) / det
        b = ((r1 - r3) * (x2 - x3) - (r2 - r3) * (x1 - x3)) / det
        tx = x1 - a * r1 - b * c1

        d = ((y1 - y3) * (c2 - c3) - (y2 - y3) * (c1 - c3)) / det
        e = ((r1 - r3) * (y2 - y3) - (r2 - r3) * (y1 - y3)) / det
        ty = y1 - d * r1 - e * c1

        rt, ct = grid[number]
        xt = a * rt + b * ct + tx
        yt = d * rt + e * ct + ty
        return (int(xt), int(yt))
