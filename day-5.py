import re
import itertools
import os
import sys

from pathlib import Path


def read_file(filename):
    BASE_DIR = Path(__file__).resolve().parent
    file_path = BASE_DIR / filename

    if not os.path.isfile(file_path):
        sys.exit(str(Path(__file__).name) + f"{filename} does not exist.")

    try:
        with open(filename, mode="r") as f:
            data = list(f.read().split(" "))

    except IOError as e:
        sys.exit(str(Path(__file__).name) + f"Unable to read file {filename}!" + str(e))

    return data


def create_possible_instructions(data):
    all_instr = []
    for x in range(4):
        all_instr.extend([list(j) for j in itertools.product(data, repeat=x)])
    all_instr_strings = ["".join(k) for k in all_instr]

    return [re.findall(r"\[(.*?)\]", instr) for instr in all_instr_strings]


def obtain_number(input):
    num = 0

    for i in input:
        if len(i) == 1:
            # [A]
            if num == 0:
                num = int(i)
            else:
                num = int(str(num) + i)
        elif i[0] == "*":
            # [*A]
            num = num * int(i[1:])
        elif i[0] == "/":
            # [/A]
            num = num // int(i[1:])
        elif i[1] == "-":
            # [A->B]
            num = int(str(num).replace(i[0], i[3]))
        elif i == "oct":
            # [oct]
            num = int(oct(num)[2:])
        elif i == "bksp":
            # [bksp]
            if len(str(num)) == 1:
                num = 0
            else:
                num = int(str(num)[:-1])
        else:
            sys.exit(f"Error!! unknown instruction received: {i}")

    return num


def obtain_all_possible_numbers(input):
    set_of_num = set()
    set_of_num.add(0)

    keep_pressing = True
    z = 1
    while keep_pressing == True:
        # just start from list of numbers you already have and add one more level of instructions on top!

        all_instr = [list(j) for j in itertools.product(input)]
        all_instr_strings = ["".join(k) for k in all_instr]
        current_instr = [re.findall(r"\[(.*?)\]", instr) for instr in all_instr_strings]

        keep_pressing = False
        set_to_add = set()

        for c in current_instr:
            for ex in set_of_num:
                num = ex
                for i in c:
                    old_num = num
                    if len(i) == 1:
                        # [A]
                        if num == 0:
                            num = int(i)
                        else:
                            num = int(str(num) + i)
                    elif i[0] == "*":
                        # [*A]
                        num = num * int(i[1:])
                    elif i[0] == "/":
                        # [/A]
                        num = num // int(i[1:])
                    elif i[1] == "-":
                        # [A->B]
                        num = int(str(num).replace(i[0], i[3]))
                    elif i == "oct":
                        # [oct]
                        num = int(oct(num)[2:])
                    elif i == "bksp":
                        # [bksp]
                        if len(str(num)) == 1:
                            num = 0
                        else:
                            num = int(str(num)[:-1])
                    else:
                        sys.exit(f"Error!! unknown instruction received: {i}")

                    if len(str(num)) > 4:
                        num = old_num

                if len(str(num)) <= 4 and num not in set_of_num:
                    set_to_add.add(num)
                    # print(ex, c, num)
                    keep_pressing = True

        set_of_num = set_of_num.union(set_to_add)

        # print(f"number of buttons {z}, set of nums is length {len(set_of_num)}")
        z += 1

    return sum(set_of_num)


def main():
    if len(sys.argv[1:]) != 1:
        sys.exit(f"Usage: uv run {Path(__file__).name} <input_data_file>")

    filename = sys.argv[1:][0]

    data = read_file(filename)

    all_instr = create_possible_instructions(data)

    # Part 1
    # Could redo part 1 with logic of part 2 for cleanliness. The speed improvement would be negligible
    all_num = set()
    for instr in all_instr:
        num = obtain_number(instr)
        all_num.add(num)
    print(f"Part 1: {sum(all_num)}")

    # Part 2
    sum_all_num = obtain_all_possible_numbers(data)
    print(f"Part 2: {sum_all_num}")


if __name__ == "__main__":
    main()
