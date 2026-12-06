#!/usr/bin/env python3

'''

PART ONE

You exit the mountain pass and turn the corner to arrive at some kind of large manufacturing facility. Although the facility produces a vast assortment of useful components, what you're here for today is multiple large tanks of magic smoke.

The Elves don't need any help loading the magic smoke onto the train, so you spend a few minutes exploring the interesting machines in the facility. In one room, a group of Elves is struggling to operate what appears to be a normal microwave.

As you approach, you discover that the Elves are just trying to figure out how to input the appropriate cook time for their lunch. Once you're close enough to read the button labels, you immediately realize the problem: this isn't actually a normal microwave at all. It's a fancy microwave.

Fancy microwaves are similar to normal microwaves. They have a screen which can display digits, and they have buttons that let you input the cook time. However, one important difference is that fancy microwaves have unusual buttons (for optimized product experience ergonomics, apparently).

The screen initially displays the value 0. The available buttons (your puzzle input) might be any of the following, where A and B are placeholders for numbers:

[A]: When pressed, appends A to the displayed value. (If the displayed value was 0, it is replaced with A instead.) So, if the screen currently shows 0, pushing [3] once would change the value to 3, and pushing it a second time would change the value to 33.
[*A]: When pressed, multiplies the displayed value by A. If the screen currently shows 0, pushing [*11] once would leave the value as 0; if the screen currently shows 123, pushing [*11] would change the value to 1353.
[/A]: When pressed, divides the displayed value by A, rounded down. If the screen currently shows 118, pushing [/7] would change the value to 16; pushing [/7] again would change the value to 2.
[A->B]: When pressed, replaces all instances of A in the displayed value with B. If the screen currently shows 101, pushing [1->8] would change the value to 808. If the screen currently shows 0, pushing [0->8] would change the value to 8.
[oct]: When pressed, replaces the displayed value with the digits of its octal representation. If the screen currently shows 123, pushing [oct] would change the value to 173; pushing [oct] a second time would change the value to 255.
[bksp]: When pressed, removes the rightmost digit of the displayed value. (If the displayed value only had one digit, the value becomes 0 instead.) If the screen currently shows 26, pushing [bksp] would change the value to 2; pushing [bksp] a second time would change the value to 0, and pushing [bksp] again would leave the value as 0.
Rather than call you every time they want to cook something in the microwave, the Elves would like to know every number that they can reach with at most three button presses (starting from the screen displaying 0).

For example, suppose the fancy microwave had these buttons:

[9] [*9] [/2] [1->9] [oct] [bksp]
Starting from 0, you could obtain the following numbers with at most three button presses (where each number is followed by an example method to obtain it):

0: (no buttons pushed)
1: [9][oct][bksp]
2: [9][/2][/2]
4: [9][/2]
5: [9][oct][/2]
8: [9][*9][bksp]
9: [9]
11: [9][oct]
13: [9][oct][oct]
36: [9][/2][*9]
40: [9][*9][/2]
49: [9][9][/2]
81: [9][*9]
89: [9][*9][1->9]
99: [9][9]
119: [9][oct][9]
121: [9][*9][oct]
143: [9][9][oct]
729: [9][*9][*9]
819: [9][*9][9]
891: [9][9][*9]
999: [9][9][9]
The sum of all of these numbers (counting each distinct number only once) is 4268.

Considering just the buttons on the Elves' fancy microwave, what is the sum of every number reachable in at most three button presses?
---

PART TWO

Sometimes, when their code is compiling, the Elves have time for more than three button presses. They'd like to know every number they can make using the buttons on the fancy microwave.

Of course, even fancy microwaves have limits, regardless of what the fancy salespeople want you to believe. In this case, the fancy microwave's screen can only display at most four digits. As a safety feature, if a button would cause the value displayed by the screen to exceed four digits, that button instead does nothing.

So, if the displayed value were 4096, pushing [*2] would change the value to 8192. However, pushing [*2] while the screen shows 8192 would have no effect, leaving the displayed value as 8192.

Consider the above example again. Starting from 0, you could obtain many different numbers with any number of button presses. The sum of every distinct number you could obtain is 35332647.

What is the sum of every number reachable in any number of button presses?

'''

import argparse
from collections import deque


class TreeNode:
    def __init__(self, val):
        self.val = val


def main(filename):

    print(filename)

    with open(filename) as file:
        buttons = [line for line in file][0].split(" ")

    # Part one

    # Different buttons do different things:
    # [A]    : appends A to the number. Eg. 0 [1] = 1. 1 [1] = 11.
    # [*A]   : multiplies displayed value by A.
    # [/A]   : divides displayed value by A.
    # [A->B] : replaces all values of A by B.
    # [oct]  : changes displayed value from dec to octal.
    # [bksp] : removes the rightmost digit of the displayed value. If only 1 digit then it becomes 0.

    # What are all the numbers we can reach with at most three button presses?

    # Use a graph and BFS to evaluate all possible numbers, limit to depth of 3 for part one

    root = TreeNode(0)

    reachable_numbers = traverse(root, buttons, 0, 3)
    print("The sum of all reachable numbers with 3 button presses is", sum(list(reachable_numbers)))

    reachable_numbers = traverse(root, buttons, 0, -1)
    print("The sum of all reachable numbers with n button presses is", sum(list(reachable_numbers)))


def traverse(root: TreeNode, buttons: list, depth: int, max_depth: int) -> list:

    queue = deque([root])
    reachable_numbers = set()

    while queue and (depth < max_depth or max_depth == -1):

        for i in range(len(queue)):

            current_node = queue.popleft()

            for button in buttons:

                new_displayed_value = perform_operation(current_node.val, button)
                if new_displayed_value not in reachable_numbers:
                    queue.append(TreeNode(new_displayed_value))
                    reachable_numbers.add(new_displayed_value)

        depth += 1

    return reachable_numbers


def perform_operation(displayed_value: int, button: str) -> int:

    chars_in_button = set(button)

    if '*' in chars_in_button:
        multiplier = int(button[2:-1])
        # Handle 4 digit max
        return displayed_value * multiplier if (displayed_value * multiplier) <= 9999 else displayed_value

    elif '/' in chars_in_button:
        divider = int(button[2:-1])
        return displayed_value // divider

    elif '>' in chars_in_button:
        old_char = button[1]
        new_char = button[4]
        new_displayed_value = list(str(displayed_value))
        for i in range(len(str(displayed_value))):
            if new_displayed_value[i] == old_char:
                new_displayed_value[i] = new_char
        return int(''.join(new_displayed_value))

    elif button == "[oct]":
        return int(oct(displayed_value)[2:6])     # Ignore "0o" prefix, only keep first 4 digits max

    elif button == "[bksp]":
        if len(str(displayed_value)) == 1:
            return 0
        return int(str(displayed_value)[:-1])

    else:
        number = int(button[1:-1])
        is_noop = displayed_value == 0 or len(str(displayed_value)) == 4
        return number if is_noop else int(str(displayed_value) + str(number))


if __name__ == "__main__":

    parser = argparse.ArgumentParser(
        description="Name of the text file to use as input"
    )

    parser.add_argument("--filename", required=True, type=str)
    args = parser.parse_args()
    filename = args.filename

    main(filename)
