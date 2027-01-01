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

# Record all the possible shape of each cell
options = {} # (row, col): every possible shape
for row, line in enumerate(grid):
    for col, cell in enumerate(line):
        if cell == ".":
            options[row, col] = set(SHAPES.keys())
        elif cell == "#":
            continue
        else:
            options[row, col] = set(grid[row][col])

# print(options)

# Go over each cell, look at its neighbors, trim down possible shapes
progress = True
while progress:
    progress = False
    for (row, col), shapes in options.items():
        for direction, (row_step, col_step, opposite) in NEIGHBORS.items():
            neighbor_shapes = options.get((row + row_step, col + col_step), set())

            can_connect = False
            can_close = not neighbor_shapes # wall or edge
            for neighbor_shape in neighbor_shapes:
                if opposite in SHAPES[neighbor_shape]:
                    can_connect = True
                else:
                    can_close = True


            for shape in list(shapes):
                opens = direction in SHAPES[shape]
                if opens and not can_connect:
                    shapes.remove(shape)
                    progress = True
                elif not opens and not can_close:
                    progress = True
                    shapes.remove(shape)

# print(options)

COST = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}

total_microsec = 0
for (row, col), shapes in options.items():
    if len(shapes) != 1:
        continue
    shape = next(iter(shapes))
    factor = 1 + row + (col * 1_000)
    microsec = COST[shape] * factor
    total_microsec += microsec

print(total_microsec)

