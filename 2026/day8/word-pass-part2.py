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
password_start += 100_000_000_000_000
# password_start = 100000000000060
password_length = int(lines[2].split("Password length: ")[1])



def get_letter_at(seed, position):
    while position >= len(seed):
        password_idx = position - len(seed)
        idx = int((2 * password_idx) ** (1/2))
        write_start = (idx ** 2 + idx) // 2
        write_start += len(seed)
        # write_end = write_start + idx

        if write_start > position:
            idx -= 1
            write_start = (idx ** 2 + idx) // 2
            write_start += len(seed)

        # read_start = idx
        read_end = 2 * idx

        # print(write_start, write_end)
        # print(read_start, read_end)


        offset = position - write_start
        position = read_end - offset
        # print(position)
    return seed[position]

password = ""
for idx in range(password_length):
    password += get_letter_at(seed, idx + password_start - 1)
print(password)

