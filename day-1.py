import numpy as np
import os
import sys

from pathlib import Path


def read_file(filename):
    """Load the given filename within the same directory. Returns a numpy array with one int per line.

    Throws an error if filename does not exist or if otherwise unable to read the input file.
    """
    BASE_DIR = Path(__file__).resolve().parent
    file_path = BASE_DIR / filename

    if not os.path.isfile(file_path):
        sys.exit(str(Path(__file__).name) + f"{filename} does not exist.")

    try:
        with open(filename, mode="r") as f:
            raw_data = [int(x) for x in f]

        data = np.array(raw_data)
    except IOError as e:
        sys.exit(
            str(Path(__file__).name)
            + f"Unable to read configuration file {filename}!"
            + str(e)
        )

    return data


def find_top_three_most_common(data):
    # each idx of counts gets +1 for a hit in data with that value
    counts = np.zeros((max(data)))

    for i in data:
        counts[i - 1] += 1

    # Which idx is max? Obtain the value, remove it from list, and repeat for other top 2

    max_val_1 = np.argmax(counts) + 1
    counts[np.argmax(counts)] = 0

    max_val_2 = np.argmax(counts) + 1
    counts[np.argmax(counts)] = 0

    max_val_3 = np.argmax(counts) + 1
    counts[np.argmax(counts)] = 0

    return max_val_1, max_val_2, max_val_3


def find_top_three_least_common(data):
    # each idx of counts gets +1 for a hit in data with that value
    counts = np.zeros((max(data)))

    for i in data:
        counts[i - 1] += 1

    # we don't want to consider zero values, so let's set those to max(data) + 1 now
    # this is the smallest number that counts can definitely NOT be!
    # it corresponds to an array with every single number being the same, and then one more, which is not possible
    for it, x in enumerate(counts):
        if x == 0:
            counts[it] = max(data) + 1

    # Which idx is min now?
    # Again, obtain the value, remove it from list, and repeat for other top 2

    min_val_1 = np.argmin(counts) + 1
    counts[np.argmin(counts)] = max(data) + 1

    min_val_2 = np.argmin(counts) + 1
    counts[np.argmin(counts)] = max(data) + 1

    min_val_3 = np.argmin(counts) + 1
    counts[np.argmin(counts)] = max(data) + 1

    return min_val_1, min_val_2, min_val_3


def main():
    if len(sys.argv[1:]) != 1:
        sys.exit(f"Usage: uv run {Path(__file__).name} <input_data_file>")

    filename = sys.argv[1:][0]

    data = read_file(filename)

    # part 1
    val1, val2, val3 = find_top_three_most_common(data)
    # Return these values multiplied
    print(f"Part 1: {val1*val2*val3}")

    # part 2
    val1, val2, val3 = find_top_three_least_common(data)
    # Return these values multiplied
    print(f"Part 2: {val1*val2*val3}")


if __name__ == "__main__":
    main()
