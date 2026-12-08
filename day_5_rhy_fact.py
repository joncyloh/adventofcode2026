example_data = "[9] [*9] [/2] [1->9] [oct] [bksp]"

import collections
import functools
import re

import data

# Functions for each button
def append_val(screen:str, val:int) -> str:
    if screen == "0":
        return str(val)
    else:
        return screen + str(val)

def multiply(screen, factor):
    return str(int(screen) * factor)

def divide(screen, divisor):
    return str(int(int(screen) / divisor))

def replace(screen, a, b):
    return screen.replace(a, b)

def octal(screen):
    return oct(int(screen))[2:]

def bksp(screen):
    new_screen = screen[0:-1]
    if not new_screen:
        return "0"
    else:
        return new_screen

def get_functions(buttons_str):
    functions = []

    # Prob can do this cleaner, loop through a dict of these, but it's easier to debug this way
    # and there's not that many button types

    append_val_buttons = re.findall(r"\[\d\]", buttons_str)
    for b in append_val_buttons:
        functions.append(functools.partial(append_val, functools.Placeholder, int(b[1])))

    multiply_buttons = re.findall(r"\[\*\d\]", buttons_str)
    for b in multiply_buttons:
        functions.append(functools.partial(multiply, functools.Placeholder, int(b[2])))

    divide_buttons = re.findall(r"\[\/\d\]", buttons_str)
    for b in divide_buttons:
        functions.append(functools.partial(divide, functools.Placeholder, int(b[2])))

    replace_buttons = re.findall(r"\[\d\-\>\d\]", buttons_str)
    for b in replace_buttons:
        functions.append(functools.partial(replace, functools.Placeholder, b[1], b[4]))

    octal_button = re.search(r"oct", buttons_str)
    if octal_button:
        functions.append(octal)

    bksp_button = re.search(r"bksp", buttons_str)
    if bksp_button:
        functions.append(bksp)

    return functions
    

def get_possible_nums(functions):
    possible_numbers = set()
    def dfs(screen, level):
        if level == 3:
            possible_numbers.add(int(screen))
            return

        for f in functions:
            new_screen = f(screen)
            dfs(new_screen, level + 1)

    dfs("0", 0)

    return possible_numbers


def get_possible_fancy_nums(functions):
    possible_numbers = set()

    queue = collections.deque()
    queue.append("0")
    while queue:
        screen = queue.popleft()
        if screen in possible_numbers:
            continue

        possible_numbers.add(screen)

        for f in functions:
            new_screen = f(screen)
            if len(new_screen) > 4:
                continue
            queue.append(new_screen)

    return possible_numbers


def main():
    # Get the functions we have available
    functions = get_functions(data.DAY_5_DATA)
    # functions = get_functions(example_data)

    # Do dfs on said functions to depth 3, get all possible numbers
    numbers = get_possible_nums(functions)

    total = 0
    for i in numbers:
        total += i

    print(total)

    fancy_numbers = get_possible_fancy_nums(functions)

    total = 0
    for i in fancy_numbers:
        total += int(i)

    print(total)

if __name__ == "__main__":
    main()