import data

EXAMPLE_DATA = ("abcde", 60, 8)


def get_password(seed, start, length):
    curr = [c for c in seed]
    n = 1

    while len(curr) < start + length:
        i = n - 1
        new_list = curr[i:i+n]
        new_list.reverse()
        curr.extend(new_list)

        n += 1

    return "".join(curr[start - 1:start + length - 1])


def main():
    input_data = data.DAY_8_DATA
    seed = input_data[0]
    start = input_data[1]
    length = input_data[2]
    print(get_password(seed, start, length))


if __name__ == "__main__":
    main()