
"""
--- Day 5: Rhythmic Factory ---
https://adventofcode.com/2026/day/5
"""

def main():

    with open("2026/day5/input.txt") as file:
        line = file.read().strip()

    # Sample test
    # line = "[9] [*9] [/2] [1->9] [oct] [bksp]"

    buttons = line.split()

    button_permutations = get_button_permutations(buttons)
    numbers_obtained = set()
    # print("button_permu", button_permutations)

    for button_permutation in button_permutations:
        displayed_value = 0
        for button in button_permutation:
            button_value = button.lstrip("[").rstrip("]")

            if button_value == "bksp":
                displayed_value = do_backspace(displayed_value)
            elif button_value == "oct":
                displayed_value = do_octal(displayed_value)
            elif button_value.startswith("*"):
                displayed_value = do_multiply(displayed_value, button_value)
            elif button_value.startswith("/"):
                displayed_value = do_divide(displayed_value, button_value)
            elif "->" in button_value:
                displayed_value = do_replace(displayed_value, button_value)
            elif button_value.isdigit():
                displayed_value = do_add(displayed_value, button_value)

            # print(button_value, displayed_value)

        # print("current_button_permu", button_permutation, "displayed_value", displayed_value)
        numbers_obtained.add(displayed_value)

    # print(numbers_obtained)
    res = sum(numbers_obtained)
    print(res)


def get_button_permutations(buttons):
    # buttons = ["A", "B", "C"]
    from collections import deque
    button_to_explore = deque([[button] for button in buttons])
    button_permutations = list(button_to_explore)
    button_to_explore_next = []
   
    while True:
        while button_to_explore:
            current_permutation = button_to_explore.popleft()
            for button in buttons:
                new_permutation = current_permutation + [button]
                if len(new_permutation) > 3:
                    continue
                else:
                    button_to_explore_next.append(new_permutation)

        if not button_to_explore_next:
            break

        button_permutations += button_to_explore_next
        button_to_explore += deque(button_to_explore_next)
        button_to_explore_next = []

    
    # print(button_permutations)

    # for button_permutation in button_permutations:
        # print(button_permutation)
    return button_permutations
        






def do_backspace(displayed_value):
    str_displayed_value = str(displayed_value)
    if not displayed_value or len(str_displayed_value) in [0, 1]:
        return 0
    return int(str_displayed_value[: len(str_displayed_value) - 1])

def do_octal(displayed_value):
     from collections import deque
     decimal = displayed_value
     list_octal = deque()
     while decimal:
         quotient = int(decimal / 8)
         str_remainder = str(decimal - (quotient * 8))
         list_octal.appendleft(str_remainder)
         decimal = quotient

     if not list_octal:
        return 0
     return int("".join(list(list_octal)))

def do_multiply(displayed_value, button_value):
    multiplicand = displayed_value
    multiplier = int(button_value[1 : ])
    product = multiplicand * multiplier
    return product

def do_divide(displayed_value, button_value):
    dividend = displayed_value
    divisor = int(button_value[1 : ])
    quotient = dividend // divisor
    return quotient

def do_replace(displayed_value, button_value):
    replace_from, replace_to = button_value.split("->")
    if not displayed_value:
        displayed_value = 0
    str_displayed_value = str(displayed_value)

    replaced_displayed_value = ""
    for digit in str_displayed_value:
        if digit != replace_from:
            replaced_displayed_value += digit
        else:
            replaced_displayed_value += replace_to
    return int(replaced_displayed_value)

def do_add(displayed_value, button_value):
    if not displayed_value:
        displayed_value = 0
    return int(str(displayed_value) + (button_value))


main()
