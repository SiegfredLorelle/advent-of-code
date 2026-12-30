"""
--- Day 7: Lava Flows ---
https://adventofcode.com/2026/day/7
"""

with open("2026/day7/input.txt") as file:
    lines = file.read().splitlines()


location_instructions = lines

# # For Tests only
# location_instructions = [
#     "A is at 10606,13707",
#     "B is +17,-161 from A",
#     "C is -91,+60 from D",
#     "E is at 10379,13888",
#     "G is +0,-0 from H",
#     "SHOVEL is between F and C",
#     "F is at 9960,13817",
#     "D is between E and B",
# ]

location_coords = {}
location_guides_from = {}
location_guides_between = {}
for instruction in location_instructions:
    if " is at " in instruction:
        location, coord = instruction.split(" is at ")
        x, y = coord.split(",")
        coord = (int(x), int(y))
        location_coords[location] =  coord

    elif " from " in instruction:
        location, location_guide = instruction.split(" is ")
        coord, location_from = location_guide.split(" from ")
        x, y  = coord.split(",")
        coord = (int(x), int(y))
        location_guides_from[location] = {"coord": coord, "location_from": location_from}

    elif "is between " in instruction:
        start, end = instruction.split(" and ")
        location = start.split(" is ")[0]
        location_guides_between[location] = (start.split()[-1], end)



def dfs(location):
    if location in location_coords:
        return location_coords[location]
    
    if location in location_guides_from:
        guide = location_guides_from[location]
        if guide["location_from"] not in location_coords:
            dfs(guide["location_from"])
        new_coord = (
            guide["coord"][0] + location_coords[guide["location_from"]][0], 
            guide["coord"][1] + location_coords[guide["location_from"]][1], 
        )
        location_coords[location] = new_coord
        return new_coord

    elif location in location_guides_between:
        guide = location_guides_between[location]
        location1 = location_coords.get(guide[0], dfs(guide[0]))
        location2 = location_coords.get(guide[1], dfs(guide[1]))
        new_coord = (
            (location1[0] + location2[0]) // 2,
            (location1[1] + location2[1]) // 2
        )
        location_coords[location] = new_coord
        return new_coord


# print(location_coords)
# print(location_guides_from)
# print(location_guides_between)

print(dfs("SHOVEL"))

