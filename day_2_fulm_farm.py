import collections

import data

pattern = "roygbv"

def give_next_col():
    while True:
        for c in pattern:
            yield c

def get_steps(instructions):
    steps = 0
    next_col = give_next_col()
    next(next_col) # Remove the first "r"

    for c in instructions:
        while c != next(next_col):
            steps += 1
        steps += 1
    print(steps)
        
def rearrange(instructions):
    # Rearrange the instrucitons for maximum length
    count_inst = collections.Counter(instructions)
    new_inst = []
    for i in range(0, -1 * len(pattern), -1):
        c = pattern[i]
        new_inst.extend([c for _ in range(count_inst[c])])
    return "".join(new_inst)

def main():
    get_steps(data.DAY_2_INSTRUCTIONS)
    get_steps(rearrange(data.DAY_2_INSTRUCTIONS))

if __name__ == '__main__':
    main()