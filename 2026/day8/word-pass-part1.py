"""
--- Day 8: Word Pass ---
https://adventofcode.com/2026/day/8
"""

with open("2026/day8/input.txt") as file:
    lines = file.read().splitlines()

# # Sample test
# lines = [
#     "Seed: abcde",
#     "Password start: 60",
#     "Password length: 8",
# ]


seed = lines[0].split("Seed: ")[1]
password_start = int(lines[1].split("Password start: ")[1])
password_length = int(lines[2].split("Password length: ")[1])

seed += seed[0]
idx = 1
while len(seed) < password_start + password_length:
    extension = (seed[idx : (2 * idx) + 1])
    seed += extension[::-1]
    idx += 1
    # print(seed, extension)

print(seed[password_start - 1: password_start + password_length - 1])

