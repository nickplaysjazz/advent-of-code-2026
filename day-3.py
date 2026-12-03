import os
import sys

from pathlib import Path


def read_file(filename):
    BASE_DIR = Path(__file__).resolve().parent
    file_path = BASE_DIR / filename

    if not os.path.isfile(file_path):
        sys.exit(str(Path(__file__).name) + f"{filename} does not exist.")

    try:
        data = []
        with open(filename, mode="r") as f:
            raw_data = list(f.read().split("\n\n"))

        for r in raw_data:
            data.append(r.split("\n"))

    except IOError as e:
        sys.exit(str(Path(__file__).name) + f"Unable to read file {filename}!" + str(e))

    return data


def count_squares(data):
    """Searches for geometric squares within the provided grid."""
    tot_sq = 0

    def check_for_sq_at_this_pos(y, x):
        """Given an x, y position, scan *forward* for any squares, and return the number identified"""
        curr_sq = 0
        max_len = len(data)

        if y >= max_len or x >= max_len:
            return 0

        ix = x + 1
        iy = y + 1
        while ix < max_len and iy < max_len:
            if data[iy][x] == "#" and data[y][ix] == "#" and data[iy][ix] == "#":
                curr_sq += 1
            ix += 1
            iy += 1

        return curr_sq

    for y, row in enumerate(data):
        for x, ch in enumerate(row):
            if ch == ".":
                continue
            else:
                tot_sq += check_for_sq_at_this_pos(y, x)

    return tot_sq


def count_rotated_squares(data):
    """Searches for geometric squares *of any rotation* within the provided grid."""
    tot_sq = 0

    def check_for_rotated_sq_at_this_pos(y, x):
        """Given an x, y position, scan *forward* for any squares *with rotation*, and return the number identified"""
        curr_sq = 0
        max_len = len(data)

        if y >= max_len or x >= max_len:
            return 0

        # Pick a second point forming the opposite corner of a potential square
        ix = x + 1
        iy = y + 1
        while ix < max_len and iy < max_len:
            # Check if any rotations of this is a square
            # The most we can rotate is one length of a side of the square
            sq_side_length = ix - x  # = iy - y
            for rot in range(0, sq_side_length):
                # Note the corners move in very specific directions as they rotate, hence the strange indices
                if (
                    data[y][x + rot] == "#"
                    and data[iy - rot][x] == "#"
                    and data[y + rot][ix] == "#"
                    and data[iy][ix - rot] == "#"
                ):
                    curr_sq += 1
            iy += 1
            ix += 1

        return curr_sq

    for y, row in enumerate(data):
        for x, _ in enumerate(row):
            # Check ALL squares, since rotations can occur even when y, x is a "."
            tot_sq += check_for_rotated_sq_at_this_pos(y, x)

    return tot_sq


def main():
    if len(sys.argv[1:]) != 1:
        sys.exit(f"Usage: uv run {Path(__file__).name} <input_data_file>")

    filename = sys.argv[1:][0]

    data = read_file(filename)

    # Part 1
    for d in data:
        sq = count_squares(d)
        print(f"Part 1: {sq}")

    # Part 2
    for d in data:
        sq = count_rotated_squares(d)
        print(f"Part 2: {sq}")


if __name__ == "__main__":
    main()
