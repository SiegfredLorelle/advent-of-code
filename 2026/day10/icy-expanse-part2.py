"""
--- Day 10: Icy Expanse ---
https://adventofcode.com/2026/day/10
"""

from collections import deque
from heapq import heappush, heappop

MOVES = ((-1, 0), (1, 0), (0, -1), (0, 1))


def find(grid, symbol):
    return [(r, c) for r, line in enumerate(grid)
            for c, tile in enumerate(line) if tile == symbol]


def distances_to_shelters(grid):
    dist = {s: 0 for s in find(grid, "S")}
    queue = deque(dist)
    while queue:
        row, col = queue.popleft()
        for dr, dc in MOVES:
            nxt = (row + dr, col + dc)
            if nxt not in dist and grid[nxt[0]][nxt[1]] != "#":
                dist[nxt] = dist[row, col] + 1
                queue.append(nxt)
    return dist


def step(grid, position, dr, dc):
    row, col = position
    if grid[row + dr][col + dc] == "#":
        return position                      # blocked, so it stays
    return row + dr, col + dc


def solve_region(grid):
    dist = distances_to_shelters(grid)
    start = tuple(find(grid, "@"))

    def estimate(robots):
        return max(dist[p] for p in robots)

    steps = {start: 0}
    heap = [(estimate(start), 0, start)]
    while heap:
        _, used, robots = heappop(heap)
        if estimate(robots) == 0 and len(set(robots)) == len(robots):
            return used
        for dr, dc in MOVES:
            moved = tuple(step(grid, p, dr, dc) for p in robots)
            if used + 1 < steps.get(moved, float("inf")):
                steps[moved] = used + 1
                heappush(heap, (used + 1 + estimate(moved), used + 1, moved))


def main():
    with open("2026/day10/input.txt") as file:
        regions = file.read().strip().split("\n\n")

    answer = 1
    for number, region in enumerate(regions, 1):
        result = solve_region(region.splitlines())
        # print("region", number, result)      # shows progress
        answer *= result
    print(answer)


main()

