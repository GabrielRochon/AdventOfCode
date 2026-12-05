#!/usr/bin/env python3

'''

PART ONE

The ever-growing train slowly rolls to a stop near an array of shipping containers at the top secret North Pole port. Although these containers surely hold many useful things, the Elves are specifically looking for a shipment of parabolas.

The shipping containers are normally well-organized, but things have fallen into mild disarray due to the recent weather. Even the barcodes on the shipping containers have been too damaged to read clearly!

You'll need to repair the shipping container barcodes before you can track down the parabolas. You go to make a list of all of the existing barcodes, but one of the Elves seems to have anticipated this situation and has already put together the list (your puzzle input) for you.

Each line of text in the list represents a single barcode. Barcodes consist of an ordered list of any of six colors: red (r), orange (o), yellow (y), green (g), blue (b), and violet (v).

However, none of the barcodes are in good condition, and parts of the barcodes can't be read at all; whenever a color can't be determined, a question mark (?) is given instead.

For example:

rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???
Because of the damage, all of the barcodes need to be reprinted. There is a barcode printer available, but it costs money to use due to a licensing agreement nobody can quite remember.

Strangely, the barcode printer charges money per instruction and not based on the length of the barcode being printed. Each instruction consists of a single color, and once you push "print", it will repeat that list of instructions until it has produced a barcode of the desired length. (Once a barcode is printed, the printer's memory is cleared automatically, so you can't reuse instructions between barcodes.)

So, to produce the barcode rgbrgbrgbr, you could provide the printer with the instructions rgbrgbrgbr, but that would be more expensive than necessary. Instead, you'll need to give it the shortest sequence of instructions possible. If you provide the printer with merely rgb, then it will repeat that sequence until the correct length is reached, producing exactly the desired output of rgbrgbrgbr (the final gb or any future rgbs are cut off automatically). So, the fewest instructions you could give the barcode printer to produce rgbrgbrgbr is 3.

The next barcode, ?rv, contains an illegible color. These colors probably weren't important anyway, so you can have the barcode printer produce any color you like in those positions. So, while instructions like orv would cause the barcode to produce output matching the two known colors in the correct positions, you can be more efficient; the instructions vr would cost only 2 and produce the barcode vrv (cutting off the next rvrvrvr...), matching all of the known colors in the barcode you're trying to replace.

The barcode o??v???y requires a minimum of five instructions to reproduce, such as ovyvo. These instructions would cause the barcode printer to produce ovyvoovy.

The barcode ??bg?v?? requires a minimum of four instructions; one way to do this is with bvbg, producing bvbgbvbg.

The barcode ??b????? requires a minimum of one instruction, b, which produces bbbbbbbb.

The fully-illegible barcode ??? can be replaced by sending the printer any instructions, so the minimum number of required instructions is one (like, for example, r, which would produce rrr).

So, in this example, the total number of instructions required to produce every barcode is 16 (3 + 2 + 5 + 4 + 1 + 1).

Figure out the fewest number of instructions required to reprint each barcode in the list. What is the total number of required instructions?
---

PART TWO

You give the Elves the barcode printer instructions, but there seems to have been a miscommunication. That document they gave you wasn't a list of barcodes - it was one barcode. They aren't sure how all the random newlines got in there.

Start by removing all of the newlines in your document; this will leave you with the actual, very long barcode that needs reprinting. For example, suppose you were originally given this document:

rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r
Removing the extra whitespace leaves you with this long barcode:

rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r
You still need to find the shortest sequence of instructions which causes the printer to eventually produce the barcode. In this example, this requires a minimum of 16 instructions, such as rrovbrgogryybvro.

What is the fewest number of instructions required to reprint the single giant barcode?

'''

import argparse
from collections import Counter


def main(filename):

    with open(filename) as file:
        barcodes = [line.rstrip() for line in file]

    # Part one

    # Each line of text is a barcode, an ordered list of 6 colors: r, o, y, g, b, v.
    # ? is an unknown (color is unreadable due to rain)
    # All barcodes need to be reprinted, but printing costs fees. Cost is per instruction. An instruction is a single color. A set of instruction repeats itself until the end of the barcode.
    # For unreadable characters, use any character you want.
    # Goal is to optimize costs.

    total_cost = get_optimized_instruction_cost(barcodes)
    print("Total cost for the individual barcodes is: ", total_cost)

    # Part two
    long_barcode = ''.join(barcodes)
    total_cost = get_optimized_instruction_cost([long_barcode])
    print("Total cost for the concatenated barcode is:", total_cost)


def get_optimized_instruction_cost(barcodes):

    total_cost = 0

    for barcode in barcodes:

        counter = Counter(barcode)

        cost = -1

        # Just need to find the smallest pattern. i is the size of subarray to evaluate.
        i = 1
        while cost == -1 and i <= len(barcode):
            # Divide barcode in subarrays of size i.
            subarrays_of_size_i = list(chunk_string(barcode, i))
            unique_substrings = list(set(subarrays_of_size_i))

            # If there are barcodes, we can attempt to create a new subarray with all non-unknown chars which satisfies the condition below
            # For this to be true, there must be max one character per index across all unique substrings, otherwise there is overlap
            # and so ? cannot be changed to a character which optimizes instruction costs
            if '?' in counter:
                # Check index 0, 1, ... i for all substrings. If more than one have a non-? characters, we cannot craft a new substring with the ?s
                non_unknown_index = {}
                can_potentially_substitute = True
                for substring in unique_substrings:
                    if can_potentially_substitute:
                        for j in range(len(substring)):
                            char = substring[j]
                            if char != '?':
                                # It's not a big deal if the index is already there for the same char from another string (eg. ["oo?", "o??", "???"])
                                # It's only a big deal if the index is present for a different char, then we cannot craft a substring that matches conditions
                                if j not in non_unknown_index:
                                    non_unknown_index[j] = char
                                elif j in non_unknown_index and non_unknown_index[j] != char:
                                    # Condition is not satisfied
                                    can_potentially_substitute = False

                if can_potentially_substitute:
                    cost = i

            else:
                # No '?' so check is easy: either there is one unique substring, or there are 2 but one is a prefix of the other
                if len(unique_substrings) == 1 or (len(unique_substrings) == 2 and same_substrings_if_truncated(unique_substrings[0], unique_substrings[1])):
                    cost = i

            i += 1

        total_cost += cost

    return total_cost


def same_substrings_if_truncated(str_a, str_b):
    if len(str_a) > len(str_b):
        return str_a[0:len(str_b)] == str_b
    else:
        return str_b[0:len(str_a)] == str_a


# Thanks https://stackoverflow.com/questions/18854620/whats-the-best-way-to-split-a-string-into-fixed-length-chunks-and-work-with-the
def chunk_string(string, length):
    return (string[0 + i: length + i] for i in range(0, len(string), length))


if __name__ == "__main__":

    parser = argparse.ArgumentParser(
        description="Name of the text file to use as input"
    )

    parser.add_argument("--filename", required=True, type=str)
    args = parser.parse_args()
    filename = args.filename

    main(filename)
