import collections

import data

INPUT_1 = "rgbrgbrgbr" # rgb
INPUT_2 = "?rv"        # vr
INPUT_3 = "o??v???y"   # o*yv*
INPUT_4 = "??bg?v??"   # *vbg
INPUT_5 = "??b?????"   # b
INPUT_6 = "???"        # *
INPUT_7 = "rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r"

# Two pointer solution?, start at first index (L == 0), and final right letter (R) - non "?"
# When changing the size, the "removed" letters must be in certain places
# o??v???y Y
# o??v???  N
# oy?v??   Y
# o?yv?    Y

#    y
# o??v     N

# v 
# o?y      N

# ?rv      Y
# vr       Y

def get_min_substr(input_str) -> int:
    # Handle some "corner" cases: 
    # all the same letter
    counter_input_str = collections.Counter(input_str)
    counter_items = counter_input_str.items()
    if len(counter_items) == 1:
        return 1

    # Number of non "?" letters in input_str
    letter_set = set(counter_input_str)
    letter_set.discard("?")
    letter_count = len(letter_set)

    # Get the indexes of the non "?" characters
    chr_index = []
    for i, c in enumerate(input_str):
        if c != "?":
            chr_index.append((i, c))

    # Initial solution:
    # i is the array index of the final non "?" char
    best_size = i + 1

    # Attempt solutions of smaller size
    new_solution_size = best_size - 1
    while new_solution_size >= letter_count:
        new_solution = {} # [index] = char
        bad_size = False
        for i, c in chr_index:
            # Get new array index of `c` for new_solution_size
            new_i = ((i + 1) % new_solution_size) - 1
            if new_i in new_solution and new_solution[new_i] != c:
                bad_size = True
                break
            new_solution[new_i] = c

        if not bad_size:
            best_size = new_solution_size

        new_solution_size -= 1

    return best_size

def main():
    print(get_min_substr(INPUT_1))
    print(get_min_substr(INPUT_2))
    print(get_min_substr(INPUT_3))
    print(get_min_substr(INPUT_4))
    print(get_min_substr(INPUT_5))
    print(get_min_substr(INPUT_6))
    print(get_min_substr(INPUT_7))

    total = 0
    part_1_data = data.DAY_4_DATA.splitlines()
    for barcode in part_1_data:
        total += get_min_substr(barcode)
    print(f"Part 1: {total}")

    part_2_data = data.DAY_4_DATA.replace("\n", "")
    print(f"Part 2: {get_min_substr(part_2_data)}")


if __name__ == "__main__":
    main()