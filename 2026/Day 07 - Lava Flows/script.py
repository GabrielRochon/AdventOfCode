#!/usr/bin/env python3

'''

PART ONE

The Elves bring the train to a stop at the base of a large volcano. An entire barrel of quantum uncertainty has been buried here under the ash and volcanic rock for security reasons.

For additional security reasons (and definitely not just because the Elf responsible for bringing the shovel forgot to bring the shovel), the Elves didn't bring the shovel.

Fortunately, there is an emergency backup shovel nearby, which can be found by following the very convenient emergency backup shovel location instructions (your puzzle input) that one of the Elves keeps taped to the inside of his hat at all times.

The location instructions describe a set of 2D locations, each named by a unique sequence of capital letters. The locations are described in the following ways:

X is at 123,456 means that location X is at coordinates 123,456.
Y is -2,+8 from X means that location Y's coordinates can be found by starting at location X and then going -2,+8 from there. (So, if X were at 123,456, then Y would be at 121,464.)
Z is between X and Y means that location Z is exactly halfway between locations X and Y. (So, if X were at 123,456 and Y were at 121,464, then Z would be at 122,460.)
For example:

A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
You can find the SHOVEL by following the instructions as necessary:

SHOVEL is between F and C. F is at 9960,13817, but C is unknown.
C is -91,+60 from D, but the location of D is unknown.
D is between E (at 10379,13888) and B (unknown).
B is +17,-161 from A (which is at 10606,13707). So, B must be at 10623,13546.
Now that B and E are known, D must be exactly halfway between them at 10501,13717.
That means C must be at 10410,13777 (-91,+60 from D).
Since SHOVEL is exactly halfway between F (9960,13817) and C, SHOVEL must be at 10185,13797.
So, in this example, the SHOVEL is at 10185,13797.

As he hands you the document from the inside of his hat, the Elf warns you to be careful; there are a lot of extra unrelated instructions in there for non-shovel things. What are the coordinates of the SHOVEL?
---

PART TWO

<Add context here>

'''

import argparse
from collections import deque


def main(filename):

    print(filename)

    instructions = []
    with open(filename) as file:
        instructions = [line.rstrip() for line in file]

    positions = {}  # Dict where val is tuple of (x,y) position

    instruction_queue = deque([])

    for instruction in instructions:
        instruction_queue.append(instruction)

    while len(instruction_queue) > 0:

        if 'SHOVEL' in positions:
            break

        instruction = instruction_queue.popleft()

        instruction_substrings = instruction.split(" ")

        if "is at" in instruction:
            # Add the position as is
            point = instruction_substrings[0]
            coordinates = instruction_substrings[3]
            x_pos = coordinates.split(',')[0]
            y_pos = coordinates.split(',')[1]
            positions[point] = (x_pos, y_pos)

        elif "from" in instruction:
            # Derive the coordinates from another existing one
            point = instruction_substrings[0]
            reference_point = instruction_substrings[-1]

            # May only happen if the reference point's instruction has been read already. If not, pop back to queue
            if reference_point not in positions:
                instruction_queue.append(instruction)
                continue

            signed_delta_x = instruction_substrings[2].split(',')[0]
            delta_x = int(signed_delta_x[1:]) if signed_delta_x[0] == '+' else -int(signed_delta_x[1:])

            signed_delta_y = instruction_substrings[2].split(',')[1]
            delta_y = int(signed_delta_y[1:]) if signed_delta_y[0] == '+' else -int(signed_delta_y[1:])

            new_x_pos = int(positions[reference_point][0]) + delta_x
            new_y_pos = int(positions[reference_point][1]) + delta_y
            positions[point] = (new_x_pos, new_y_pos)

        else:
            # Between points
            point = instruction_substrings[0]

            reference_point1 = instruction_substrings[3]
            reference_point2 = instruction_substrings[5]

            # May only happen if the reference point's instruction has been read already. If not, pop back to queue
            if reference_point1 not in positions or reference_point2 not in positions:
                instruction_queue.append(instruction)
                continue

            halfway_point_x = (int(positions[reference_point1][0]) + int(positions[reference_point2][0])) // 2
            halfway_point_y = (int(positions[reference_point1][1]) + int(positions[reference_point2][1])) // 2

            # halfway_point_x = int(positions[reference_point1][0]) + (int(positions[reference_point1][1]) - int(positions[reference_point1][0])) // 2
            # halfway_point_y = int(positions[reference_point2][0]) + (int(positions[reference_point2][1]) - int(positions[reference_point2][0])) // 2

            positions[point] = (halfway_point_x, halfway_point_y)

    print("SHOVEL is at coordinates", positions['SHOVEL'])


if __name__ == "__main__":

    parser = argparse.ArgumentParser(
        description="Name of the text file to use as input"
    )

    parser.add_argument("--filename", required=True, type=str)
    args = parser.parse_args()
    filename = args.filename

    main(filename)
