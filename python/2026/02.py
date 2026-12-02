# Advent of Code 2026
# Day 2: Fulminating Farmland


def calculate_distance(iter, pattern="roygbv"):
    p1 = 0
    for i, p in enumerate(iter[:-1]):
        t = iter[i+1]
        pi = pattern.index(p)
        ti = pattern.index(t)

        if ti > pi:
            p1 += ti - pi
        else:
            p1 += (len(pattern) - pi) + ti
    return p1


def main(input_path: str) -> tuple[int | str, int | str]:
    with open(input_path) as f:
        instructions = "r" + f.read()

    p1 = calculate_distance(instructions)
    p2 = calculate_distance(sorted(instructions, key="rvbgyo".index))

    return p1, p2
