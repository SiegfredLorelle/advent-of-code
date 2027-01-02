"""
--- Day 11: Sprawling Warehouse ---
https://adventofcode.com/2026/day/11
"""

with open("2026/day11/input.txt") as file:
    lines = file.read().splitlines()

# Sample test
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


def main():
    INSTRUCTION_SIZE = len(logistical_software)
    stack = [(2026, 2026)]  # ranges of acc still valid, as (low, high)

    for instruction_idx in range(1, INSTRUCTION_SIZE + 1):
        instruction = logistical_software[-instruction_idx]
        instruction = instruction.split(" = ")[1]
        instruction = instruction.split(" if ")

        next_stack = []
        for acc_low, acc_high in stack:
            # undo both ends; subtraction swaps which one is smaller
            a = solve_instruction(acc_low, instruction[0])
            b = solve_instruction(acc_high, instruction[0])
            new_acc_low, new_acc_high = min(a, b), max(a, b)

            if len(instruction) == 1:
                next_stack.append((new_acc_low, new_acc_high))
            else:
                condition = instruction[1]
                # scenario 1, we ran the instruction
                add_part(next_stack, new_acc_low, new_acc_high, condition, True)
                # scenario 2, skip the instruction
                add_part(next_stack, acc_low, acc_high, condition, False)

        stack = merge(next_stack)

    total_valid_item_nums = 0
    for acc_low, acc_high in stack:
        total_valid_item_nums += acc_high - acc_low + 1
    print(total_valid_item_nums)


def add_part(next_stack, acc_low, acc_high, condition, wanted):
    """Keep the part of the range where the condition equals wanted."""
    _, sign, number = condition.split()
    number = int(number)
    if sign == "<":
        if wanted:
            acc_high = min(acc_high, number - 1)
        else:
            acc_low = max(acc_low, number)
    else:
        if wanted:
            acc_low = max(acc_low, number + 1)
        else:
            acc_high = min(acc_high, number)

    if acc_low <= acc_high:
        next_stack.append((acc_low, acc_high))


def merge(stack):
    """Join ranges that touch, so there are fewer of them."""
    merged = []
    for acc_low, acc_high in sorted(stack):
        if merged and acc_low <= merged[-1][1] + 1:
            merged[-1] = (merged[-1][0], max(merged[-1][1], acc_high))
        else:
            merged.append((acc_low, acc_high))
    return merged


def solve_instruction(acc, instruction):
    left, sign, right = instruction.split()
    if left == "acc":
        left = acc
    if right == "acc":
        right = acc
    left = int(left)
    right = int(right)
    acc = left - right
    return acc


main()

