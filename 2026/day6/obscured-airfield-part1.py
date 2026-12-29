
"""
--- Day 6: Obscured Airfield ---
https://adventofcode.com/2026/day/6
"""

with open("2026/day6/input.txt") as file:
    lines = file.read().splitlines()

# # Sample test
# instruction_manual = [
#     "7-8",
#     "6-9,8",
#     "1-4,6",
#     "5-7,6,2",
#     "9-2,4",
#     "3-1",
#     "8-3",
# ]

instruction_manual = lines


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




# Remove every light connected to less then 4 other lights, until there is 1 left
while len(adj_list) > 1:
    lights_to_remove = []
    for light, lights_connected in adj_list.items():
        if len(lights_connected) < 4: 
            lights_to_remove.append(light)

    for light in lights_to_remove:
        for light_to_remove in adj_list[light]:
            adj_list[light_to_remove].remove(light)
        adj_list.pop(light)

print(list(adj_list.keys())[0])


