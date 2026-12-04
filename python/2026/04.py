# Advent of Code 2026
# Day 4: Perilous Pier


def step_length_works(barcode, x):
    for i, c in enumerate(barcode):
        if i+x >= len(barcode):
            return True
        if c == "?":
            continue
        if barcode[i+x] == c or barcode[i+x] == "?":
            continue
        return False
    return False


def populate(barcode, x) -> bool:
    """returns whether populate was successful"""
    for i, c in enumerate(barcode):
        if i+x >= len(barcode):
            return True
        if c == "?" or barcode[i+x] == c:
            continue
        if barcode[i+x] == "?":
            barcode[i+x] = c
            continue
        return False


def calculate_min_instructions(barcode):
    step_length = len(set(barcode.replace("?", "")))
    while True:
        if not step_length_works(barcode, step_length):
            step_length += 1
            continue

        extended = [c for c in barcode + "?"*len(barcode)]
        if populate(extended, step_length) and step_length_works(extended, step_length):
            return step_length
        step_length += 1


def main(input_path: str) -> tuple[int | str, int | str]:
    with open(input_path) as f:
        data = f.read()

    barcodes = data.split()
    p1 = sum([calculate_min_instructions(code) for code in barcodes])

    barcode = data.replace("\n", "")
    p2 = calculate_min_instructions(barcode)

    return p1, p2
