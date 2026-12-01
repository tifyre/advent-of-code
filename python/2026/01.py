# Advent of Code 2026
# Day 1: Dusty Shed


from math import prod


def main(input_path: str) -> tuple[int | str, int | str]:
    with open(input_path) as f:
        puzzle_input = f.read().split()

    ids = list(set(puzzle_input))
    ids.sort(key = puzzle_input.count)

    p1 = prod(map(int, ids[:3]))
    p2 = prod(map(int, ids[-3:]))

    return p1, p2


if __name__ == "__main__":
    main()
