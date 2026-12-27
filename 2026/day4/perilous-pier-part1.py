"""
--- Day 4: Perilous Pier ---
https://adventofcode.com/2026/day/4
"""


def main():
    with open("2026/day4/input.txt") as file:
        lines = file.read().splitlines()


    barcodes = lines
    # barcodes = ["rgbrgbrgbr"]
    # barcodes = ["?rv"]
    # barcodes = [
    #     "rgbrgbrgbr",
    #     "?rv",
    #     "o??v???y",
    #     "??bg?v??",
    #     "??b?????",
    #     "???",
    # ]

    instruction_size_for_barcodes = []

    for barcode in barcodes:

        min_instruction_length = 0
        curr_instruction_size_for_barcodes = []
        barcodes_wout_wildcards = get_all_possibilities(barcode)
        for barcode in barcodes_wout_wildcards:

            for instruction_length in range(1, len(barcode) + 1):
                barcode_idx, instruction = get_instruction(barcode, instruction_length)

                curr_min_instruction_length = 0
                if is_instruction_valid(barcode_idx, barcode, instruction):
                    curr_min_instruction_length = len(instruction)
                    # print("min instruction", curr_min_instruction_length)
                    curr_instruction_size_for_barcodes.append(curr_min_instruction_length)
                    break

        min_instruction_length = min(curr_instruction_size_for_barcodes)
        instruction_size_for_barcodes.append(min_instruction_length)
        # print("curr instruction_size_for_barcodes", curr_instruction_size_for_barcodes)
        # print("curr min_instruction_length", curr_min_instruction_length)
    # print("instruction_size_for_barcodes", instruction_size_for_barcodes)
    # print("min_instruction_length", min_instruction_length)


    total_instructions = sum(instruction_size_for_barcodes)
    print(total_instructions)






def get_all_possibilities(barcode):
    barcodes = []
    def dfs(idx, curr_barcode):
        if idx >= len(barcode):
            return barcodes.append(curr_barcode)

        if barcode[idx] == "?":
            for color in "roygbv":
                dfs(idx + 1, curr_barcode + color)
        else:
            dfs(idx + 1, curr_barcode + barcode[idx])

    dfs(0, "")
    return barcodes




def get_instruction(barcode, instruction_length):
    instruction = ""
    barcode_idx = 0
    while len(instruction) != instruction_length:
        instruction += barcode[barcode_idx]
        barcode_idx += 1
    return barcode_idx, instruction


def is_instruction_valid(barcode_idx, barcode, instruction):
    while barcode_idx <= len(barcode):
        start_idx = barcode_idx
        end_idx = start_idx + len(instruction)
        next_instruction = barcode[start_idx: end_idx]

        if not isInstructionSame(instruction, next_instruction):
            break
        else:
            # print("instruction", instruction, "next instruction", next_instruction)
            # print(start_idx, end_idx)
            barcode_idx = end_idx

    if barcode_idx <= len(barcode):
        return False
    return True



def isInstructionSame(instruction, next_instruction):
    for color_idx, color in enumerate(next_instruction):
        if color != instruction[color_idx]:
            return False
    return True


main()

