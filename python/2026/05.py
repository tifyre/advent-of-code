# Advent of Code 2026
# Day 5: Rhythmic Factory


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


def main(input_path: str) -> tuple[int | str, int | str]:
    with open(input_path) as f:
        buttons = f.read().split()

    visited_p1, visited_p2 = {"0"}, {"0"}

    queue = [("0", 0)]
    while queue:
        val, depth = queue.pop(0)
        for button in buttons:
            new_val = press_button(button, val)
            if depth < 3 and new_val not in visited_p1:
                visited_p1.add(new_val)
            if len(new_val) <= 4 and new_val not in visited_p2:
                visited_p2.add(new_val)
                queue.append((new_val, depth+1))

    return sum(map(int, visited_p1)), sum(map(int, visited_p2))
