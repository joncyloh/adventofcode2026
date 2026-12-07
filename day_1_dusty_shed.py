import collections

import data

def handle_raw(raw_data: str) -> list[int]:
    return raw_data.splitlines()

def main():
    num_list = handle_raw(data.DAY_1_RAW_INPUT)
    count = collections.Counter(num_list)
    most_common_3_multiplied = 1
    for i in [int(x) for x, _ in count.most_common(3)]:
        most_common_3_multiplied = most_common_3_multiplied * i

    print(f"Most common 3 multiplied:  {most_common_3_multiplied}")

    least_common_3_multiplied = 1
    new_count = [(freq, val) for val, freq in count.most_common()]
    ascending_list = sorted(new_count)[:3]
    for i in [int(x) for _, x in ascending_list]:
        least_common_3_multiplied = least_common_3_multiplied * i

    print(f"Least common 3 multiplied: {least_common_3_multiplied}")

if __name__ == '__main__':
    main()