import copy
import fnmatch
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
            raw_data = list(f.read().split("\n"))
            data = [r for r in raw_data if r[0] != "#"]

    except IOError as e:
        sys.exit(str(Path(__file__).name) + f"Unable to read file {filename}!" + str(e))

    return data


def count_num_instr(code):
    """Split barcode into sub-barcodes of a fixed length, and compare the letters between subcodes. Repair ? or reject when a mismatch occurs."""
    for l in range(1, len(code)):
        is_working = True
        subcodes = [code[i : i + l] for i in range(0, len(code), l)]

        master_subcode = subcodes[0]
        for s in subcodes:
            for it, n in enumerate(s):
                if n != master_subcode[it]:
                    if master_subcode[it] == "?":
                        # Replace ? in master subcode with letter if possible
                        master_subcode = (
                            master_subcode[:it] + n + master_subcode[it + 1 :]
                        )
                    elif n == "?":
                        continue
                    else:
                        is_working = False
                        break

        if is_working == True:
            return l

    return len(code)


def main():
    if len(sys.argv[1:]) != 1:
        sys.exit(f"Usage: uv run {Path(__file__).name} <input_data_file>")

    filename = sys.argv[1:][0]

    data = read_file(filename)

    # Part 1
    running_sum = 0
    for d in data:
        num_instr = count_num_instr(d)
        running_sum += num_instr
    print(f"Part 1: {running_sum}")

    # Part 2
    long_code = "".join(data)
    num_instr = count_num_instr(long_code)
    print(f"Part 2: {num_instr}")


if __name__ == "__main__":
    main()
