# Advent of Code 2026
# Day 2: Fulminating Farmland


def calculate_distance(instructions, pattern="roygbv"):
    distance = 0

    for i, pos in enumerate(instructions[:-1]):
        next = instructions[i+1]
        pos_idx = pattern.index(pos)
        next_idx = pattern.index(next)

        distance += (next_idx - pos_idx) % len(pattern) or len(pattern)

    return distance


def main(input_path: str) -> tuple[int | str, int | str]:
    with open(input_path) as f:
        instructions = "r" + f.read()

    p1 = calculate_distance(instructions)
    p2 = calculate_distance(sorted(instructions, key="rvbgyo".index))

    return p1, p2
