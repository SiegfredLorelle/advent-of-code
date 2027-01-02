"""
--- Day 10: Icy Expanse ---
https://adventofcode.com/2026/day/10
"""

from collections import deque


def bfs(grid, start):
    """Fewest steps from start to every cell it can reach."""
    dist = {start: 0}
    queue = deque([start])
    while queue:
        row, col = queue.popleft()
        for nxt in ((row - 1, col), (row + 1, col), (row, col - 1), (row, col + 1)):
            if nxt not in dist and grid[nxt[0]][nxt[1]] != "#":
                dist[nxt] = dist[row, col] + 1
                queue.append(nxt)
    return dist


def find(grid, symbol):
    """Every (row, col) that holds the symbol."""
    return [(r, c) for r, line in enumerate(grid)
            for c, tile in enumerate(line) if tile == symbol]


def best_total(costs):
    """Cheapest way to give every robot its own shelter."""
    cache = {}  # shelters used -> cheapest cost for the remaining robots

    def dfs(robot, used):
        if robot == len(costs):
            return 0
        if used in cache:
            return cache[used]

        best = float("inf")
        for s in range(len(costs[robot])):
            if s not in used:
                total = costs[robot][s] + dfs(robot + 1, used | {s})
                best = min(best, total)

        cache[used] = best
        return best

    return dfs(0, frozenset())


def solve_region(grid):
    shelters = find(grid, "S")
    costs = []  # costs[robot][shelter]
    for robot in find(grid, "@"):
        dist = bfs(grid, robot)
        costs.append([dist.get(s, 10**9) for s in shelters])  # 10**9: unreachable
    return best_total(costs)


def main():
    with open("2026/day10/input.txt") as file:
        regions = file.read().strip().split("\n\n")

    # print("most robots in a region:", max(r.count("@") for r in regions))

    answer = 1
    for region in regions:
        answer *= solve_region(region.splitlines())
    print(answer)


main()

