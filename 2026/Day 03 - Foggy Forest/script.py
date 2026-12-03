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

As you're finishing your analysis, one of the Elves points out that the local afforestation protocols don't actually require that the trees be planted in a grid-aligned way. The resulting squares might be rotated!

Your job is once again to count squares, but now, you'll need to include squares at any rotation. For example, these maps each contain one square:

#...#
.....
.....
.....
#...#
.#...
....#
.....
#....
...#.
..#..
.....
#...#
.....
..#..
....#..
.......
#......
.......
......#
.......
..#....
These maps each contain 6 squares (four small squares, a medium square, and a large square):

#..#..#
.......
.......
#..#..#
.......
.......
#..#..#
..#....
....#..
.#....#
...#...
#....#.
..#....
....#..
This map contains 5 squares:

#.###
.##.#
##.##
.#.#.
.##.#
This map contains 196 squares:

#######
#######
#######
#######
#######
#######
#######
Analyze your map again. Allowing for rotated squares, how many squares does the map contain?

'''

import argparse


def main(filename):

    print(filename)

    with open(filename) as file:
        puzzle_input = [list(line.rstrip()) for line in file]

    # Part one: trees are grid-aligned

    # With an incredible complexity of O(n^4)!

    # Pin one corner (i,j), try all other corners for >= i+1 and >= j+1.
    # If all corners == '#' then we have a tree square.
    squares = 0
    squares_rotated = 0

    width = len(puzzle_input[0])
    height = len(puzzle_input)

    for i in range(width - 1):
        for j in range(height - 1):

            # k is the added width/height of the square to attempt the square comparison with
            k = 1
            while i + k < width and j + k < height:
                if puzzle_input[i][j] == '#' and puzzle_input[i][j + k] == '#' and puzzle_input[i + k][j] == '#' and puzzle_input[i + k][j + k] == '#':
                    squares += 1

                # Part two: now need to also consider rotations
                # For square formed by (i,j), (i+k, j), (i, j+k), (i+k, j+k), test all other rotated forms
                '''
                .#...       (i,j+l)
                ....#       (i+l,j+k)
                .....
                #....       (i+k-l,j)
                ...#.       (i+k,j+k-l)
                '''

                for l in range(1, k):
                    if puzzle_input[i][j + l] == '#' and puzzle_input[i + l][j + k] == '#' and puzzle_input[i + k - l][j] == '#' and puzzle_input[i + k][j + k - l] == '#':
                        squares_rotated += 1

                k += 1

    print("The map contains", squares, "squares")
    print("The map contains", squares + squares_rotated, "squares if you include rotations")


if __name__ == "__main__":

    parser = argparse.ArgumentParser(
        description="Name of the text file to use as input"
    )

    parser.add_argument("--filename", required=True, type=str)
    args = parser.parse_args()
    filename = args.filename

    main(filename)
