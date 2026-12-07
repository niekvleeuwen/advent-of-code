import pathlib

COLORS = ['r', 'o', 'y', 'g', 'b', 'v']
MAPPING = {
    a: {b: (j - i - 1) % 6 + 1 for j, b in enumerate(COLORS)}
    for i, a in enumerate(COLORS)
}

def read_input() -> list[str]:
    with open(pathlib.Path(__file__).parent.resolve() / "input.txt") as f:
        return list(f.read())


def calculate_distance_for_instruction_set(instructions: list[str]):
    distance = 0
    current_color = 'r'
    for instruction in instructions:
        distance += MAPPING[current_color][instruction]
        current_color = instruction

    return distance


def calc_next_furthers_available_instruction(instruction: str, instructions_left):
    unique_instructions_left = list(set(instructions_left))
    color_mapping = MAPPING[instruction]

    largest_color = None
    for o in unique_instructions_left:

        if largest_color is None or color_mapping[o] > color_mapping[largest_color]:
            largest_color = o

    return largest_color


def calculate_furthest_available_instructions(instructions: list[str]):
    instructions_left = instructions.copy()
    new_instructions = []

    current_color = 'r'
    while len(instructions_left) > 0:
        next_color = calc_next_furthers_available_instruction(current_color, instructions_left)

        new_instructions.append(next_color)
        instructions_left.remove(next_color)
        current_color = next_color

    return calculate_distance_for_instruction_set(new_instructions)

def main():
    instructions = read_input()

    part_1 = calculate_distance_for_instruction_set(instructions)
    part_2 = calculate_furthest_available_instructions(instructions)

    print(f"Part 1: {part_1}")
    print(f"Part 2: {part_2}")

if __name__ == "__main__":
    main()
