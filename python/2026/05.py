# Advent of Code 2026
# Day 5: Rhythmic Factory


from itertools import product


def press_button(button:str, val:str) -> str:
    if len(button) == 3:
        return button[1] if val == "0" else val + button[1]
    elif "*" in button:
        return str(int(val) * int(button[2]))
    elif "/" in button:
        return "0" if val == "0" else str(int(val) // int(button[2]))
    elif "->" in button:
        return val.replace(button[1], button[4])
    elif "oct" in button:
        return format(int(val), "o")
    elif "bksp" in button:
        return "0" if len(val) == 1 else val[:-1]


def part_one(data):
    combinations = product(data, repeat=3)

    values = []
    for combination in combinations:
        val = "0"
        for button in combination:
            val = press_button(button, val)
        values.append(int(val))

    return sum(set(values))


def part_two(data):
    visited = ["0"]
    queue = ["0"]

    while queue:
        val = queue.pop(0)
        for button in data:
            new_val = press_button(button, val)
            if len(new_val) <= 4 and new_val not in visited:
                visited.append(new_val)
                queue.append(new_val)

    return sum(map(int, visited))


def main(input_path: str) -> tuple[int | str, int | str]:
    with open(input_path) as f:
        data = f.read().split()

    p1 = part_one(data)
    p2 = part_two(data)

    return p1, p2
