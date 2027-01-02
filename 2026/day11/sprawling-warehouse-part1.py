"""
--- Day 11: Sprawling Warehouse ---
https://adventofcode.com/2026/day/11
"""

with open("2026/day11/input.txt") as file:
    lines = file.read().splitlines()

# # Sample test
# logistical_software = [
#     "acc = acc + 48 if acc < 460", 
#     "acc = 1538 - acc", 
#     "acc = 2109 - acc if acc > 1055", 
#     "acc = acc + 513", 
#     "acc = acc + -8 if acc > 1554", 
#     "acc = 3937 - acc", 
#     "acc = 4773 - acc if acc > 2385", 
#     "acc = acc + 1 if acc > 2380", 
#     "acc = 4765 - acc if acc < 2382", 
#     "acc = acc + -1 if acc < 2384", 
#     "acc = 4769 - acc if acc < 2385", 
#     "acc = acc + -359", 
# ]

logistical_software = lines

acc = 2026
for instruction in logistical_software:
    instruction = instruction.split(" = ")[1]
    instruction = instruction.split(" if ")
    print(instruction)

    condition = True
    if len(instruction) == 2:
        condition = instruction.pop()
        condition = eval(condition)

    if condition:
        acc = eval(instruction.pop())

print(acc)

