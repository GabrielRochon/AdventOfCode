#!/usr/bin/env python3

'''

PART ONE

<Add context here>

---

PART TWO

<Add context here>

'''

import argparse


def main(filename):

    print(filename)


if __name__ == "__main__":

    parser = argparse.ArgumentParser(
        description="Name of the text file to use as input"
    )

    parser.add_argument("--filename", required=True, type=str)
    args = parser.parse_args()
    filename = args.filename

    main(filename)
