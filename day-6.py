import copy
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
            raw_data = list(f.read().split('\n'))

        data = {}
        for r in raw_data:
            node, raw_connencts = r.split('-')
            data[int(node)] = set([int(x) for x in raw_connencts.split(',')])

    except IOError as e:
        sys.exit(str(Path(__file__).name) + f"Unable to read file {filename}!" + str(e))

    return data

def find_all_connections(my_dict):
    """Takes an input dictionary with nodes as keys and connecting edges as values. This returns a dict with ALL connections noted instead of just partial"""
    my_new_dict = my_dict.copy()

    for node, edges in my_dict.items():
        for edge in edges:
            if edge in my_new_dict:
                my_new_dict[edge].add(node)
            else:
                my_new_dict[edge] = set([node])

    return my_new_dict


def find_central_node(all_connections):
    """Find the central node by deleting outer layer, then repeating"""
    graph = copy.deepcopy(all_connections)

    while len(graph.keys()) > 1:
        removed_values = [key for key, val in graph.items() if len(val) < 3]
        for x in removed_values:
            update_nodes = graph.pop(x)
            for n in update_nodes:
                graph[n].remove(x)

    center_val = [key for key in graph.keys()]
    return center_val[0]


def traverse_graph(input_node, all_connections_dict):
    """Starting at a given input node, find the minimum taxicab distance to other node by a breadth-first search."""
    distances = [-1] * (max(all_connections_dict.keys())+1)

    # dummy value to keep indices otherwise nice. always ignore distances[0]!
    distances[0] = -2

    distances[input_node] = 0
    k = 1
    while -1 in distances:
        # find the maximum distance, and then travel one node further
        next_nodes = [i for i, x in enumerate(distances) if x == max(distances)]
        next_nodes_neighbors = set()

        for j in next_nodes:
            next_nodes_neighbors = next_nodes_neighbors.union(all_connections_dict[j])

        for j in next_nodes_neighbors:
            if distances[j] == -1: 
                distances[j] = k      

        k += 1

    return distances

def main():
    if len(sys.argv[1:]) != 1:
        sys.exit(f"Usage: uv run {Path(__file__).name} <input_data_file>")

    filename = sys.argv[1:][0]

    data = read_file(filename)

    all_connections = find_all_connections(data)

    central_node = find_central_node(all_connections)
    print(f"Part 1: {central_node}")


    id1_coords = [11, 20]
    id2_coords = [10, 22]
    id3_coords = [12, 20]

    #id1_coords = [47, 30]
    #id2_coords = [29, 59]
    #id3_coords = [56, 35]


    # then find position of node with ID 2026



    

if __name__ == "__main__":
    main()
