"""
--- Day 12: Unfathomable Workshop ---
https://adventofcode.com/2026/day/12
"""

from heapq import heappush, heappop

with open("2026/day12/input.txt") as file:
    lines = file.read().splitlines()

SAMPLE = """
Room "T":

92tt9
2929t
TTt2T
ttt29
99t9t

##.##
##..#
..#..
#...#
##.##


Room "t":

t9tt9
9t2tt
t9t9t
tt22t
9tt29

##.##
##..#
..#..
#..##
##.##


Room "9":

92229
ttt9t
t2ttt
t9t29
9tt9t

##.##
###.#
..#..
#.###
##.##


Room "2":

92299
222t2
222t2
9t222
29229

##.##
#..##
..#..
##..#
##.##
"""
# lines = SAMPLE.splitlines()   # uncomment to run the sample

EXPANSIONS = 8

# side: (row step, col step, the side you arrive on in the next cell)
SIDES = {
    "up": (-1, 0, "down"),
    "down": (1, 0, "up"),
    "left": (0, -1, "right"),
    "right": (0, 1, "left"),
}


def parse(lines):
    recursive, mundane = {}, {}
    text = "\n".join(lines)
    for block in text.split('Room "')[1:]:
        rows = [row.strip() for row in block.splitlines() if row.strip()]
        name, grids = rows[0][0], rows[1:]
        half = len(grids) // 2          # first grid, then second grid
        recursive[name] = grids[:half]
        mundane[name] = grids[half:]
    return recursive, mundane


def door_costs(grid, parts):
    """Fewest steps between every pair of doors of one room."""
    size = len(grid)
    mid = size // 2
    doors = {"up": (0, mid), "down": (size - 1, mid),
             "left": (mid, 0), "right": (mid, size - 1)}
    costs = {}

    for start in SIDES:
        # a state is (row, col, side): standing at that door of that cell
        first = (*doors[start], start)
        if grid[first[0]][first[1]] not in parts:   # a wall
            continue
        best = {first: 0}
        queue = [(0, first)]
        while queue:
            steps, state = heappop(queue)
            if steps > best[state]:
                continue
            row, col, side = state
            moves = []

            # 1. walk through this cell to another of its doors
            for other in SIDES:
                cost = parts[grid[row][col]].get((side, other))
                if cost is not None:
                    moves.append(((row, col, other), cost))

            # 2. step out of this door into the neighbouring cell
            row_step, col_step, arrive = SIDES[side]
            r, c = row + row_step, col + col_step
            if 0 <= r < size and 0 <= c < size and grid[r][c] in parts:
                moves.append(((r, c, arrive), 1))

            for nxt, cost in moves:
                if steps + cost < best.get(nxt, float("inf")):
                    best[nxt] = steps + cost
                    heappush(queue, (steps + cost, nxt))

        for end, (row, col) in doors.items():
            if end != start and (row, col, end) in best:
                costs[start, end] = best[row, col, end]
    return costs


def main():
    recursive, mundane = parse(lines)

    # a floor tile is a single spot, so crossing it costs nothing
    floor = {".": {(a, b): 0 for a in SIDES for b in SIDES if a != b}}
    rooms = {name: door_costs(grid, floor) for name, grid in mundane.items()}

    # build bigger rooms out of smaller ones
    for _ in range(EXPANSIONS + 1):
        rooms = {name: door_costs(grid, rooms) for name, grid in recursive.items()}

    print(rooms["T"]["left", "right"])

main()

