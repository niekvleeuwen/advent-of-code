import pathlib
from itertools import combinations


def read_input() -> list[str]:
    with open(pathlib.Path(__file__).parent.resolve() / "input.txt") as f:
        return [list(i) for i in f.read().splitlines()]


def main():
    input_lst = read_input()

    coordinate_trees = set()
    for y, row in enumerate(input_lst):
        for x, coordinate_val in enumerate(row):
            if coordinate_val == "#":
                # Tree
                coordinate_trees.add((x, y))

    coordinate_combinations = combinations(coordinate_trees, 2)

    count_aligned = 0
    count_any_rotation = 0
    for (x1, y1), (x2, y2) in coordinate_combinations:
        dx = x2 - x1
        dy = y2 - y1

        # diagonal grid-aligned square
        if abs(dx) == abs(dy) and dx != 0:
            if (x1, y2) in coordinate_trees and (x2, y1) in coordinate_trees:
                count_aligned += 1

        # squares at any rotation
        sum_x = x1 + x2
        sum_y = y1 + y2
        if (sum_x + sum_y) % 2:
            continue
        corner_a = ((sum_x - dy) // 2, (sum_y + dx) // 2)
        corner_b = ((sum_x + dy) // 2, (sum_y - dx) // 2)
        if corner_a in coordinate_trees and corner_b in coordinate_trees:
            count_any_rotation += 1

    # every square has two diagonals
    print(f"Part 1: {count_aligned // 2}")
    print(f"Part 2: {count_any_rotation // 2}")


if __name__ == "__main__":
    main()
