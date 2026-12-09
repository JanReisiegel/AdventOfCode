'''Helper functions for day 9 of Advent of Code 2026.'''
from collections import deque

DIRS = {"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}
OPPOSITE = {"U": "D", "D": "U", "L": "R", "R": "L"}

TILE_TO_DIRS = {
    "|": frozenset({"U", "D"}),
    "-": frozenset({"L", "R"}),
    "F": frozenset({"D", "R"}),
    "7": frozenset({"D", "L"}),
    "L": frozenset({"U", "R"}),
    "J": frozenset({"U", "L"}),
}
DIRS_TO_TILE = {v: k for k, v in TILE_TO_DIRS.items()}


def deduce_traces(grid: list[str]) -> list[str]:
    '''Deduce the traces in the grid using a fast algorithm.'''
    rows = len(grid)
    cols = len(grid[0])

    edges = {
        (r, c): {d: None for d in DIRS}
        for r in range(rows)
        for c in range(cols)
        if grid[r][c] != "#"
    }

    queue = deque()
    in_queue = set()

    def enqueue(r: int, c: int):
        if (r, c) in edges and (r, c) not in in_queue:
            queue.append((r, c))
            in_queue.add((r, c))

    def set_edge(r: int, c: int, d: str, val: bool):
        if (r, c) not in edges or edges[(r, c)][d] is not None:
            return

        edges[(r, c)][d] = val
        enqueue(r, c)

        dr, dc = DIRS[d]
        nr, nc = r + dr, c + dc
        if (nr, nc) in edges:
            edges[(nr, nc)][OPPOSITE[d]] = val
            enqueue(nr, nc)

    # 1. Inicializace hranic, překážek '#' a známých dílků
    for r in range(rows):
        for c in range(cols):
            ch = grid[r][c]
            if ch == "#":
                continue

            for d, (dr, dc) in DIRS.items():
                nr, nc = r + dr, c + dc
                if not (0 <= nr < rows and 0 <= nc < cols) or grid[nr][nc] == "#":
                    set_edge(r, c, d, False)

            if ch in TILE_TO_DIRS:
                connected = TILE_TO_DIRS[ch]
                for d in DIRS:
                    set_edge(r, c, d, d in connected)

    # 2. Šíření omezení pouze přes dotčená políčka ve frontě
    while queue:
        r, c = queue.popleft()
        in_queue.remove((r, c))

        cell_edges = edges[(r, c)]
        trues = sum(1 for v in cell_edges.values() if v is True)
        falses = sum(1 for v in cell_edges.values() if v is False)

        if trues == 2:
            for d, v in cell_edges.items():
                if v is None:
                    set_edge(r, c, d, False)
        elif falses == 2:
            for d, v in cell_edges.items():
                if v is None:
                    set_edge(r, c, d, True)

    # 3. Sestavení výsledné mřížky
    result = []
    for r in range(rows):
        row_chars = []
        for c in range(cols):
            if grid[r][c] == "#":
                row_chars.append("#")
                continue

            cell_edges = edges[(r, c)]
            if None in cell_edges.values():
                row_chars.append(".")
            else:
                connected = frozenset(d for d, v in cell_edges.items() if v)
                row_chars.append(DIRS_TO_TILE[connected])
        result.append("".join(row_chars))

    return result


def solve_single_loop(grid: list[str]) -> list[str] | None:
    rows = len(grid)
    cols = len(grid[0])

    cells = [
        (r, c)
        for r in range(rows)
        for c in range(cols)
        if grid[r][c] != "#"
    ]
    total_cells = len(cells)
    if total_cells == 0:
        return list(grid)

    edges = {cell: {"U": None, "D": None, "L": None, "R": None} for cell in cells}
    other_end = {cell: cell for cell in cells}
    comp_edges = {cell: 0 for cell in cells}
    trail = []
    loop_closed = False

    def rollback(mark: int):
        nonlocal loop_closed
        while len(trail) > mark:
            action = trail.pop()
            kind = action[0]
            if kind == "e":
                edges[action[1]][action[2]] = None
            elif kind == "end":
                other_end[action[1]] = action[2]
            elif kind == "c":
                comp_edges[action[1]] = action[2]
            elif kind == "closed":
                loop_closed = action[1]

    def set_other_end(u, val):
        if other_end[u] != val:
            trail.append(("end", u, other_end[u]))
            other_end[u] = val

    def set_comp_edges(u, val):
        if comp_edges[u] != val:
            trail.append(("c", u, comp_edges[u]))
            comp_edges[u] = val

    def set_edge(u: tuple[int, int], d: str, val: bool, queue: list) -> bool:
        nonlocal loop_closed
        cur = edges[u][d]
        if cur is not None:
            return cur == val

        dr, dc = DIRS[d]
        v = (u[0] + dr, u[1] + dc)
        if v not in edges:
            if val:
                return False
            trail.append(("e", u, d))
            edges[u][d] = False
            queue.append(u)
            return True

        trail.append(("e", u, d))
        edges[u][d] = val

        opp = OPPOSITE[d]
        trail.append(("e", v, opp))
        edges[v][opp] = val

        queue.append(u)
        queue.append(v)

        if val is True:
            end_u = other_end[u]
            end_v = other_end[v]

            if end_u == v:
                cycle_edges = comp_edges[u] + 1
                if cycle_edges != total_cells:
                    return False
                trail.append(("closed", loop_closed))
                loop_closed = True
                set_comp_edges(u, cycle_edges)
                set_comp_edges(v, cycle_edges)
            else:
                new_len = comp_edges[end_u] + comp_edges[end_v] + 1
                set_other_end(end_u, end_v)
                set_other_end(end_v, end_u)
                set_comp_edges(end_u, new_len)
                set_comp_edges(end_v, new_len)

        return True

    def propagate(queue: list) -> bool:
        idx = 0
        while idx < len(queue):
            u = queue[idx]
            idx += 1

            ce = edges[u]
            trues = (ce["U"] is True) + (ce["D"] is True) + (ce["L"] is True) + (ce["R"] is True)
            falses = (ce["U"] is False) + (ce["D"] is False) + (ce["L"] is False) + (ce["R"] is False)

            if trues > 2 or falses > 2:
                return False

            if trues == 2:
                for d in ("U", "D", "L", "R"):
                    if ce[d] is None and not set_edge(u, d, False, queue):
                        return False
            elif falses == 2:
                for d in ("U", "D", "L", "R"):
                    if ce[d] is None and not set_edge(u, d, True, queue):
                        return False
        return True

    # 1. Inicializace
    init_queue = []
    for r, c in cells:
        u = (r, c)
        ch = grid[r][c]
        for d, (dr, dc) in DIRS.items():
            if (r + dr, c + dc) not in edges:
                if not set_edge(u, d, False, init_queue):
                    return None

        if ch in TILE_TO_DIRS:
            connected = TILE_TO_DIRS[ch]
            for d in ("U", "D", "L", "R"):
                if not set_edge(u, d, d in connected, init_queue):
                    return None

    if not propagate(init_queue):
        return None

    def pick_next_branch():
        best_cell = None
        best_dir = None
        best_score = 99

        for u in cells:
            ce = edges[u]
            unknowns = 0
            trues = 0
            first_none = None

            for d in ("U", "D", "L", "R"):
                v = ce[d]
                if v is None:
                    unknowns += 1
                    if first_none is None:
                        first_none = d
                elif v is True:
                    trues += 1

            if unknowns == 0:
                continue

            # Priorita: nejméně neznámých hran, přednostně u rozpracované cesty (trues == 1)
            score = unknowns * 2 + (0 if trues == 1 else 1)
            if score < best_score:
                best_score = score
                best_cell = u
                best_dir = first_none
                if score == 4:  # unknowns == 2 and trues == 1 (nejlepší možný stav)
                    break

        return best_cell, best_dir

    # 2. Iterativní backtracking bez limitu rekurze
    first_cell, first_dir = pick_next_branch()
    if first_cell is None:
        if not loop_closed:
            return None
    else:
        # Zásobník stavů: [buňka, směr, pozice_v_trailu, index_pokusu (0=True, 1=False)]
        stack = [[first_cell, first_dir, len(trail), 0]]
        solved = False

        while stack:
            frame = stack[-1]
            cell, chosen_dir, mark, guess_idx = frame

            if guess_idx == 2:
                stack.pop()
                continue

            frame[3] += 1
            rollback(mark)

            guess = (guess_idx == 0)  # Nejprve True, při návratu False
            q = []
            if set_edge(cell, chosen_dir, guess, q) and propagate(q):
                next_cell, next_dir = pick_next_branch()
                if next_cell is None:
                    if loop_closed:
                        solved = True
                        break
                else:
                    stack.append([next_cell, next_dir, len(trail), 0])

        if not solved:
            return None

    # 3. Převod vyřešených hran zpět na znaky
    result = []
    for r in range(rows):
        row_chars = []
        for c in range(cols):
            if grid[r][c] == "#":
                row_chars.append("#")
            else:
                ce = edges[(r, c)]
                connected = frozenset(d for d in ("U", "D", "L", "R") if ce[d])
                row_chars.append(DIRS_TO_TILE[connected])
        result.append("".join(row_chars))

    return result
