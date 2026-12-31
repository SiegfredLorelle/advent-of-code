"""
--- Day 7: Lava Flows ---
https://adventofcode.com/2026/day/7
"""

with open("2026/day7/input.txt") as file:
    lines = file.read().splitlines()


location_instructions = lines

# # For Tests only
# location_instructions = [
#     "P is at 3,2",
#     "Y is +10,+20 from X",
#     "X is between P and Y",
# ]

def main():
    known = {} # name: (terms, (x,y))
    for instruction in location_instructions:
        terms, coord = parse(instruction)

        # print("terms:", terms, "coord", coord, "knonw", known, "BEFORE")
        terms, coord = substitute(terms, coord, known)
        if not terms:
            continue

        location, coefficient = terms.popitem()
        other_terms = {
            curr_location: -curr_coefficient / coefficient 
            for curr_location, curr_coefficient in terms.items()
        }
        coord = (coord[0] / coefficient, coord[1] / coefficient)

        known_values = (other_terms, coord)
        for old_location, (old_terms, old_coord) in known.items():
            if location in old_terms:
                old_terms, old_coord_change = substitute(old_terms, (0 , 0), {location: known_values})
                known[old_location] = (
                    old_terms, 
                    (old_coord[0] - old_coord_change[0], old_coord[1] - old_coord_change[1])
                )
        known[location] = known_values

        # print("terms:", terms, "coord", coord, "knonw", known, "AFTER")

    x, y = known["X"][1]
    print(f"{int(x)},{int(y)}")

            # print(location_variable, coefficient, coord)

    # print(known)


def substitute(terms, coord, known):
    x, y = coord
    for ref_location in list(terms.keys()):
        if ref_location in known:
            coefficient = terms.pop(ref_location)
            other_terms, ref_coords = known[ref_location]
            x -= (coefficient * ref_coords[0])
            y -= (coefficient * ref_coords[1])

            for other_location, other_coefficient in other_terms.items():
                terms[other_location] = terms.get(other_location, 0) + coefficient * other_coefficient
                if terms[other_location] == 0:
                    del terms[other_location]

    return terms, (x, y)



def parse(instruction):
    """
    Turns location instruction into a linear equation 
    with format sum of (coefficient * location variable) = (x, y)
    """
    if " is at " in instruction:
        location, coord = instruction.split(" is at ")
        x, y = coord.split(",")
        coord = (int(x), int(y))
        terms = {location: 1}

    elif " from " in instruction:
        location, location_guide = instruction.split(" is ")
        coord, location_from = location_guide.split(" from ")
        x, y  = coord.split(",")
        coord = (int(x), int(y))
        terms = {location: 1, location_from: -1}

    elif "is between " in instruction:
        start, end = instruction.split(" and ")
        location = start.split(" is ")[0]
        between_location1 = start.split()[-1]
        between_location2 = end
        terms = {
            location: 2,
            between_location1:  -1,
            between_location2: -1,
        }
        coord = (0, 0)

    return terms, coord


# parse("DPKR is at +323,-99")
# parse("DPKR is +323,-99 from X")
# parse("DPKR is between QM and CP")

main()

