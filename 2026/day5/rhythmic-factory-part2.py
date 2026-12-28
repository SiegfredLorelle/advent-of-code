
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

    to_explore = [0]
    seen = {0}
   
    while to_explore:
        value = to_explore.pop()
        for button in buttons:
            new_value = press_button(value, button)
            if new_value <= 9999 and new_value not in seen:
                seen.add(new_value)
                to_explore.append(new_value)

    res = sum(seen)
    print(res)


def press_button(displayed_value, button):
    button_value = button.lstrip("[").rstrip("]")

    if button_value == "bksp":
        return do_backspace(displayed_value)
    elif button_value == "oct":
        return do_octal(displayed_value)
    elif button_value.startswith("*"):
        return do_multiply(displayed_value, button_value)
    elif button_value.startswith("/"):
        return do_divide(displayed_value, button_value)
    elif "->" in button_value:
        return do_replace(displayed_value, button_value)
    elif button_value.isdigit():
        return do_add(displayed_value, button_value)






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

