# Advent of Code 2026
# Day 3: Foggy Forest


def main(input_path: str) -> tuple[int | str, int | str]:
    with open(input_path) as f:
        grid = f.read().split()

    p1, p2 = 0, 0
    for y1, row in enumerate(grid[:-1]):
        for x1, c in enumerate(row):
            if c != "#":
                continue

            for dy, row2 in enumerate(grid[y1::]):
                for dx, c2 in enumerate(row2[x1+1::]):
                    if c2 != "#":
                        continue

                    dx += 1 # account for slice starting at [x1+1]
                    x2 = x1 + dx
                    y2 = y1 + dy

                    if x2 >= len(grid) or y2 + dx >= len(grid) or x1 < dy:
                        continue

                    p1 += y1 == y2 and grid[y1 + dx][x1] == "#" and grid[y2 + dx][x2] == "#"
                    p2 += grid[y1 + dx][x1 - dy] == "#" and grid[y2 + dx][x2 - dy] == "#"

    return p1, p2
