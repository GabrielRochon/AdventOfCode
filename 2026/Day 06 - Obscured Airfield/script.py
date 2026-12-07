#!/usr/bin/env python3

'''

PART ONE

Visibility from the storms is so bad that you don't even notice the towering control tower until you're almost right next to it. Although there haven't been any planes in or out recently, an entire delivery of pixie dust is still here from one of the last planes that made it in. Since it's not a very safe substance to handle, the Elves shoo you away while they transfer it to the train.

Because no planes are flying, the airfield staff are taking this opportunity to install a completely new airfield lighting system. The lighting system is a large, square grid of lights; each light is connected to the orthogonally (not diagonally) adjacent lights by wires.

There's just one problem: the lighting system is currently all tangled up, and the Elves are having trouble untangling it. Fortunately, it comes with an instruction manual (your puzzle input) which describes which lights are connected to which other lights.

For example, suppose you had the following instruction manual:

7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
Each line of text contains the ID of a light, a dash, and then a comma-separated list of other light IDs that the first light is connected to. So, the line 7-8 means "light 7 is connected to light 8", while the line 5-7,6,2 means "light 5 is connected to light 7, light 6, and light 2" (but says nothing about whether lights 7, 6, or 2 are connected with each other). Connections aren't directional; 1-2 means the same thing as 2-1.

Visually, the above example unfolds into the following shape:

4--9--2
|  |  |
1--6--5
|  |  |
3--8--7
To begin, the Elves would like to know the ID of the light which is exactly in the middle of the grid. In the above example, the ID of the light in the middle of the grid is 6.

Analyze the wire connections described in the instruction manual. What is the ID of the light which is exactly in the middle of the grid?
---

PART TWO

Based on your analysis, the Elves start to untangle the giant grid of lights and wires. Directly connected lights are all the same distance apart, and the wires neatly form squares with lights at the corners. However, they quickly realize a new problem: they don't know the correct orientation for the grid!

Fortunately, the lighting system also comes with a method that can be used to set up the grid in exactly the correct orientation by putting the lights with IDs 1, 2, and 3 at specific coordinates:

The light with ID 1 goes at coordinates 47,30.
The light with ID 2 goes at coordinates 29,59.
The light with ID 3 goes at coordinates 56,35.
After flipping and rotating the grid appropriately to line up those lights at the necessary positions, the lighting system is correctly oriented.

In the above example, if you were to instead place the light with ID 1 at 11,20, place the light with ID 2 at 10,22, and place the light with ID 3 at 12,20, then the light with ID 7 would end up at coordinates 12,22. (This example uses much smaller coordinates for light IDs 1, 2, and 3 because it unfolds into a much smaller shape than your actual input. Your actual input should use the three coordinates in the list above.)

Once the lighting system is correctly positioned, what are the coordinates of the light with ID 2026?

'''

import argparse
import math
from collections import deque


def main(filename):

    instructions = []

    with open(filename) as file:
        instructions = [line.rstrip() for line in file]

    # Build a graph based on the instructions, traversal will tell us what's in the middle

    # For a 3x3 grid, the distance from a corner to the middle is 2.
    # For a 5x5 grid, the distance from a corner to the middle is 4.
    # Hence, for a nxn grid, the distance from a corner to the middle is ((n-1) / 2) * 2 which simplifies to just n-1.

    # We also know that the matrix is square, so n = sqrt(len(nodes)).

    # We know the corner since it has 2 neighbors only. From each corner, travel to neighbors in a DFS fashion n-1 times.
    # There should only be one node reached by all 4 corners with this distance, and that's the middle node.

    nodes = {}

    for instruction in instructions:
        light_id = instruction.split('-')[0]
        neighbors = instruction.split('-')[1].split(",")

        if light_id not in nodes:
            nodes[light_id] = neighbors
        else:
            unique_neighbors = list(set(nodes[light_id] + neighbors))
            nodes[light_id] = unique_neighbors

        for neighbor in neighbors:
            if neighbor not in nodes:
                nodes[neighbor] = [light_id]
            else:
                nodes[neighbor].append(light_id)

    # Get the 4 corners
    corner_light_ids = []
    for node, neighbors in nodes.items():
        if len(neighbors) == 2:
            corner_light_ids.append(node)

    # From the 4 corners, BFS n-1 times, return the nodes reached
    n = int(math.sqrt(len(nodes)))
    nodes_reached = {}     # Dict with the node reached and how many times it was reached. Once one of those == 4 this is our middle!

    for corner in corner_light_ids:

        # Get the list of nodes reached after n - 1 steps. This is BFS
        queue = deque([corner])
        depth = 0
        visited = set([corner])

        while depth <= n - 1:

            nodes_to_explore_at_level = len(queue)

            for i in range(nodes_to_explore_at_level):

                current_node = queue.popleft()

                if current_node not in nodes_reached:
                    nodes_reached[current_node] = 1
                else:
                    nodes_reached[current_node] += 1

                if nodes_reached[current_node] == 4 and depth == n - 1:
                    print("The middle of the grid is light #", current_node)

                # Add neighbors to continue traversal
                for neighbor in nodes[current_node]:
                    if neighbor not in visited:
                        queue.append(neighbor)
                        visited.add(neighbor)       # Prevents multiple nodes from adding the neighbor on the same iteration.

            depth += 1

    # For part two: establish coordinates based on file name
    first_three_coordinates = [(47, 30), (29, 59), (56, 35)] if filename == "puzzleinput.txt" else [(11, 20), (10, 22), (12, 20)]
    print(first_three_coordinates)

    # Pin coordinate #1 to get the right translation
    # Hahaha wtf


if __name__ == "__main__":

    parser = argparse.ArgumentParser(
        description="Name of the text file to use as input"
    )

    parser.add_argument("--filename", required=True, type=str)
    args = parser.parse_args()
    filename = args.filename

    main(filename)
