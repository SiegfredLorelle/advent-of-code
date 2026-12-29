
"""
--- Day 6: Obscured Airfield ---
https://adventofcode.com/2026/day/6
"""

from collections import deque
with open("2026/day6/input.txt") as file:
    lines = file.read().splitlines()

# # Sample test
instruction_manual = [
    "7-8",
    "6-9,8",
    "1-4,6",
    "5-7,6,2",
    "9-2,4",
    "3-1",
    "8-3",
]
instruction_manual = lines

# Build Adjacent List to determine which lights are conencted to a light
adj_list = {}
for instruction in instruction_manual:
    str_light_from, str_light_to = instruction.split("-")
    list_light_to = list(str_light_to.split(","))
    int_light_from = int(str_light_from)
    list_light_to = [int(str_light) for str_light in list_light_to] 

    if int_light_from not in adj_list:
        adj_list[int_light_from] = set()

    for light_to in list_light_to:
        if light_to  not in adj_list:
            adj_list[light_to] = set()
        adj_list[int_light_from].add(light_to)
        adj_list[light_to].add(int_light_from)


# Build the grid of lights
corner_lights = set()
edge_lights = set()
for light, connected_lights in adj_list.items():
    if len(connected_lights) == 2:
        corner_lights.add(light)
    elif len(connected_lights) == 3:
        edge_lights.add(light)

def dfs(path, curr_light):
    if path and curr_light in corner_lights:
        return path + [curr_light]
    for light_to_explore in adj_list[curr_light]:
        if light_to_explore in path or light_to_explore not in edge_lights|corner_lights:
            continue
        res = dfs(path + [curr_light], light_to_explore)
        if res:
            return res

first_row = dfs([], next(iter(corner_lights)))

# Finish building the gird of lights, the first row, builds the 2nd, the 2nd builds the 3rd
grid = [first_row]
used_lights = set(first_row)
prev_row = first_row
while prev_row:
    curr_row = []
    for idx, light in enumerate(prev_row):
        light_below = (set(adj_list[light]) - used_lights)
        if not light_below:
            break
        light_below = int(light_below.pop())
        used_lights.add(light_below)
        curr_row.append(light_below)

    if curr_row:
        grid.append(curr_row)
    prev_row = curr_row


# print(grid)



# Look for 1, 2 and 3 to to give their coordinates and find the direction
# Test
light1_coord = (11, 20)
light2_coord = (10, 22)
light3_coord = (12, 20)

light1_coord = (47, 30)
light2_coord = (29, 59)
light3_coord = (56, 35)

light1_to_light2_distance = (light2_coord[0] - light1_coord[0], light2_coord[1] - light1_coord[1])
light2_to_light3_distance = (light3_coord[0] - light2_coord[0], light3_coord[1] - light2_coord[1])
light3_to_light1_distance = (light1_coord[0] - light3_coord[0], light1_coord[1] - light3_coord[1])


def check_grid(grid):
    for row_idx, row in enumerate(grid):
        for col_idx, cell in enumerate(row):
            if cell == 1:
                light1_grid_coord = (row_idx, col_idx)
            if cell == 2:
                light2_grid_coord = (row_idx, col_idx)
            if cell == 3:
                light3_grid_coord = (row_idx, col_idx)

    light1_to_light2_grid_distance = (light2_grid_coord[0] - light1_grid_coord[0], light2_grid_coord[1] - light1_grid_coord[1])
    light2_to_light3_grid_distance = (light3_grid_coord[0] - light2_grid_coord[0], light3_grid_coord[1] - light2_grid_coord[1])
    light3_to_light1_grid_distance = (light1_grid_coord[0] - light3_grid_coord[0], light1_grid_coord[1] - light3_grid_coord[1])

    diff_from_grid = (light1_to_light2_distance, light2_to_light3_distance, light3_to_light1_distance)
    diff_from_instruction = (light1_to_light2_grid_distance, light2_to_light3_grid_distance, light3_to_light1_grid_distance)
    if diff_from_instruction == diff_from_grid:
        return True
    return False


check_grid(grid)

# Apply the rotation and shift to ID 2026
def rotate_grid():
    def horizontal_flip(grid):
        flipped_grid = []
        for row in grid:
            new_row = row[::-1]
            flipped_grid.append(new_row)
        return flipped_grid

    def vertical_flip(grid):
        return grid[::-1] 

    def rotate(grid):
        rotated_grid = []
        for row in range(len(grid) - 1, - 1, -1):
            new_row = []
            for col in range(len(grid)):
                new_row.append(grid[col][row])
            rotated_grid.append(new_row)
        return rotated_grid

    grid1 = grid
    grid2 = horizontal_flip(grid1)
    grid3 = rotate(grid1)
    grid4 = vertical_flip(grid3)
    grid5 = rotate(grid3)
    grid6 = horizontal_flip(grid5)
    grid7 = rotate(grid5)
    grid8 = vertical_flip(grid7)

    return [grid1, grid2, grid3, grid4, grid5, grid6, grid7, grid8]

for grid in rotate_grid():
    if check_grid(grid):
        break

looking_for = 7 # For Test
looking_for = 2026

given_light_coord = None
looking_for_coord = None
for row_idx, row in enumerate(grid):
    for col_idx, light in enumerate(row):
        if light == looking_for:
            looking_for_coord = (row_idx, col_idx)
        elif not given_light_coord and light == 1:
            given_light_coord = (row_idx, col_idx)

diff = (looking_for_coord[0] - given_light_coord[0], looking_for_coord[1] - given_light_coord[1])
res = (light1_coord[0] + diff[0], light1_coord[1] + diff[1])
print(res)

