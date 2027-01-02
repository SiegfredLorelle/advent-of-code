"""
--- Day 9: Peaceful Parlor ---
https://adventofcode.com/2026/day/1
"""

with open("2026/day9/input.txt") as file:
    lines = file.read().splitlines()

# # Tests
# lines = [
#     "...#..",
#     "......",
#     "F...F.",
#     "L..7..",
#     "......",
#     "...#..",
# ]
# 
# lines = [
#     "F-7",
#     "|#|",
#     "L-J",
# ]
# 
# lines = [
#     "..........",
#     ".|.F..|...",
#     "..|....-..",
#     "...L.F-..J",
#     "L...#...-.",
#     ".....-...|",
#     "..7#L..|..",
#     "|.........",
#     "..||..-.-.",
#     "..........",
# ]

grid = [list(line) for line in lines]


SHAPES = {
        "-": {"left", "right"},
        "|": {"up", "down"},
        "F": {"down", "right"},
        "7": {"down", "left"},
        "L": {"up", "right"},
        "J": {"up", "left"},
}

NEIGHBORS = {
    "up": (-1, 0, "down"),
    "down": (1, 0, "up"),
    "left": (0, -1, "right"),
    "right": (0, 1, "left"),
}

COSTS = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}

def trim(options, to_check):
    """Part 1 logic. Returns False if some cell has no shape left."""
    while to_check:
        row, col = to_check.pop()
        shapes = options[row, col]
        for direction, (row_step, col_step, opposite) in NEIGHBORS.items():
            neighbor = options.get((row + row_step, col + col_step), set())
            can_connect = any(opposite in SHAPES[s] for s in neighbor)
            can_close = not neighbor or any(opposite not in SHAPES[s] for s in neighbor)
            bad = {s for s in shapes
                   if not (can_connect if direction in SHAPES[s] else can_close)}
            if bad:
                shapes = shapes - bad          # new set, so copies stay safe
                options[row, col] = shapes
                if not shapes:
                    return False
                for r_step, c_step, _ in NEIGHBORS.values():
                    near = (row + r_step, col + c_step)
                    if near in options:
                        to_check.add(near)
                to_check.add((row, col))
    return True


def links(options, cell, sure):
    """Neighbors this cell definitely (sure) or possibly connects to."""
    combine = set.intersection if sure else set.union
    for direction in combine(*(SHAPES[s] for s in options[cell])):
        row_step, col_step, _ = NEIGHBORS[direction]
        yield cell[0] + row_step, cell[1] + col_step


def reachable(options, start, sure):
    seen, stack = {start}, [start]
    while stack:
        for near in links(options, stack.pop(), sure):
            if near not in seen:
                seen.add(near)
                stack.append(near)
    return seen


def can_be_one_loop(options):
    # everything must still be able to join up
    if len(reachable(options, next(iter(options)), False)) < len(options):
        return False
    # no small loop may already be closed
    done = set()
    for cell in options:
        if cell not in done:
            group = reachable(options, cell, True)
            done |= group
            closed = all(len(list(links(options, c, True))) == 2 for c in group)
            if closed and len(group) < len(options):
                return False
    return True


def main(grid):

    options = {}
    for row, line in enumerate(grid):
        for col, cell in enumerate(line):
            if cell != "#":
                options[row, col] = set(SHAPES) if cell == "." else {cell}

    to_try = [(options, set(options))]          # boards still to explore
    while to_try:
        board, to_check = to_try.pop()
        if not trim(board, to_check) or not can_be_one_loop(board):
            continue                             # dead end
        unsure = [c for c in board if len(board[c]) > 1]
        if not unsure:
            return sum(COSTS[next(iter(s))] * (1 + r + 1000 * c)
                       for (r, c), s in board.items())
        cell = min(unsure, key=lambda c: len(board[c]))
        for shape in board[cell]:                # guess each possibility
            guess = dict(board)
            guess[cell] = {shape}
            near = {(cell[0] + r, cell[1] + c) for r, c, _ in NEIGHBORS.values()}
            to_try.append((guess, {n for n in near if n in guess} | {cell}))
    raise ValueError("no single loop found")


res = main(grid)
print(res)

