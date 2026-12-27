"""
--- Day 4: Perilous Pier ---
https://adventofcode.com/2026/day/4
"""


def main():
    with open("2026/day4/input.txt") as file:
        lines = file.read().splitlines()


    barcodes = lines
    # barcodes = [
    #     "rro??",
    #     "?g",
    #     "?g???",
    #     "??r?????",
    #     "??g?",
    #     "??",
    #     "yy?v?o",
    #     "???v",
    #     "b?g??",
    #     "?y??v?or",
    #     "????r?o",
    #     "??",
    #     "?????",
    #     "?r??v?r",
    # ]


    barcode = "".join(barcodes)

    for instruction_length in range(1, len(barcode) + 1):
        if is_length_valid(barcode, instruction_length):
            print(instruction_length)
            break



def is_length_valid(barcode, length):
    for start in range(length):
        colors = set(barcode[start : : length])
        colors.discard("?")
        if len(colors) > 1:
            return False
    return True

main()

