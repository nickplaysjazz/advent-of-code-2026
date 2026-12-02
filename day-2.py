import numpy as np
import os
import sys

from pathlib import Path


def read_file(filename):
    BASE_DIR = Path(__file__).resolve().parent
    file_path = BASE_DIR / filename

    if not os.path.isfile(file_path):
        sys.exit(str(Path(__file__).name) + f"{filename} does not exist.")

    try:
        raw_data = []
        with open(filename, mode="r") as f:
            for x in f:
                # Optional comment line since today has several examples
                if x[0] != '#':
                    raw_data.append([str(i) for i in x if i != '\n'])

        data = raw_data
    except IOError as e:
        sys.exit(
            str(Path(__file__).name)
            + f"Unable to read configuration file {filename}!"
            + str(e)
        )

    return data

def calc_distance(dat):
    """Counts dist to next letter in sequence roygbv"""
    dist = 0
    let = ['r', 'o', 'y', 'g', 'b', 'v']
    current_place = 0

    # How far is next letter from current letter? 
    for i in dat:
        place = let.index(i)
        trav_dist = place - current_place 

        # Wrap negatives to positive
        if trav_dist == 0:
            trav_dist = 6

        while trav_dist < 0:
            trav_dist += 6

        current_place = place
        dist += trav_dist

    return dist

def calc_max_dist(dat):
    """Returns max distance a rearranged sequence could obtain"""
    dist = 0
    let = ['r', 'o', 'y', 'g', 'b', 'v']
    current_place = 0
    suggested_trav_dist = 0
    place_to_move = 0

    # Should pick max letter available first
    # Scan ahead to pick max distance
    while len(dat) > 0:
        trav_dist = 0
        for i in dat:
            place = let.index(i)
            suggested_trav_dist = place - current_place 

            # Wrap negatives to positive
            if suggested_trav_dist == 0:
                suggested_trav_dist = 6

            while suggested_trav_dist < 0:
                suggested_trav_dist += 6

            if suggested_trav_dist > trav_dist:
                trav_dist = suggested_trav_dist
                place_to_move = place
                rm_i = i
                # We can never move more than 6
                if trav_dist == 6:
                    break            

        # Execute best move
        dist += trav_dist
        place = place_to_move
        current_place = place
        dat.remove(rm_i)
        #print(current_place, dist, i, dat)


    return dist

def main():
    if len(sys.argv[1:]) != 1:
        sys.exit(f"Usage: uv run {Path(__file__).name} <input_data_file>")

    filename = sys.argv[1:][0]

    data = read_file(filename)

    # Part 1
    for ex in data:
        dist = calc_distance(ex)
        print(f"Part 1: {dist}")

    # Part 2 
    for ex in data:
        max_dist = calc_max_dist(ex)
        print(f"Part 2: {max_dist}")



if __name__ == "__main__":
    main()