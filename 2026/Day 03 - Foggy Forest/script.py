#!/usr/bin/env python3

'''

PART ONE

The train comes to a stop in a large, misty forest. The Elves are here for petrichor, and they need the highest quality petrichor possible. The best petrichor comes from natural forests, but the Elves are having trouble remembering whether this part of the forest is natural or artificial.

The local afforestation protocols call for trees in artificial forests to be somewhat evenly spaced, causing them to sometimes appear in predictable arrangements. Even if the forest has been left unattended for a while, these predictable arrangements can sometimes still be detected.

That's where you come in. The Elves hand you a map of all of the trees in the area (your puzzle input).

The map is a grid where each position either contains a tree (#) or just ground (.). Your job is to count the number of times that four trees occur exactly at the four corners of a grid-aligned square.

For example, each of these small maps contains one square:

#...#
.....
.....
.....
#...#
.#..#
.....
.....
.#..#
.....
.....
.....
.##..
.##..
.....
#.###
.##.#
##.##
.#.#.
.##.#
These maps each contain two squares:

#..#
.##.
.##.
#..#
#...#
.....
..#.#
.....
#.#.#
#...#..
.......
..#...#
.......
#...#..
.......
..#...#
.##..
.##.#
.....
#.##.
..##.
This map contains 5 squares (four small and one large):

#.#.#
.....
#.#.#
.....
#.#.#
This map contains 30 squares:

#####
#####
#####
#####
#####
Analyze your map of all the trees in the area. How many squares does the map contain?

---

PART TWO

<Add context here>

'''

import argparse


def main(filename):

    print(filename)

    with open(filename) as file:
        puzzle_input = [list(line.rstrip()) for line in file]

    # Not an optimal solution, for a matrix of size m x n it's O(m * n * min(m, n)) ~= O(n^3) ?

    # Pin one corner (i,j), try all other corners for >= i+1 and >= j+1. 
    # If all corners == '#' then we have a tree square.
    squares = 0

    width = len(puzzle_input[0])
    height = len(puzzle_input)

    for i in range(width - 1):
        for j in range(height - 1):

            # Easy miss: if (i,j) is not a tree
            if puzzle_input[i][j] != '#':
                continue

            # k is the added width/height of the square to attempt the square comparison with
            k = 1
            while i + k < width and j + k < height:
                if puzzle_input[i][j + k] == '#' and puzzle_input[i + k][j] == '#' and puzzle_input[i + k][j + k] == '#':
                    squares += 1
                k += 1

    print("The maps contains", squares, "squares")


if __name__ == "__main__":

    parser = argparse.ArgumentParser(
        description="Name of the text file to use as input"
    )

    parser.add_argument("--filename", required=True, type=str)
    args = parser.parse_args()
    filename = args.filename

    main(filename)
