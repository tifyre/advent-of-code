# Advent of Code 2026
# Day 2: Fulminating Farmland


def calculate_distance(iter, pattern="roygbv"):
    distance = 0

    for i, pos in enumerate(iter[:-1]):
        next = iter[i+1]
        pos_idx = pattern.index(pos)
        next_idx = pattern.index(next)

        if next_idx > pos_idx:
            distance += next_idx - pos_idx
        else:
            distance += (len(pattern) - pos_idx) + next_idx

    return distance


def main(input_path: str) -> tuple[int | str, int | str]:
    with open(input_path) as f:
        instructions = "r" + f.read()

    p1 = calculate_distance(instructions)
    p2 = calculate_distance(sorted(instructions, key="rvbgyo".index))

    return p1, p2
