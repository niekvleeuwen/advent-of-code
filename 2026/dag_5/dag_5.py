from pathlib import Path

import click


def read_input(file_path: Path) -> list[list[str]]:
    """Read input."""
    with open(file_path) as f:
        return set([op.lstrip("[").rstrip("]") for op in f.read().split(" ")])


def calculate_new_value(value: int, op: str) -> int:
    new_value = value
    # Multiply
    if op.startswith("*"):
        new_value *= int(op[1:])
    # Divide
    elif op.startswith("/"):
        new_value //= int(op[1:])
    # Replace
    elif "->" in op:
        value_to_replace, replacement_value = op.split("->")
        new_value = int(str(value).replace(value_to_replace, replacement_value))
    # Octal conversion
    elif op == "oct":
        new_value = int(oct(value)[2:])
    # Backspace
    elif op == "bksp":
        if not str(value) == "0":
            new_value = str(value)[:-1]
            new_value = int(new_value) if new_value else 0
    # Append
    elif op.isdigit():
        if value == 0:
            new_value = int(op)
        else:
            new_value = int(str(value) + op)
    else:
        raise ValueError(f"Unknown operation: {op}")

    if len(str(new_value)) <= 4:
        value = new_value

    return value


def part1(puzzle_input: list[str], presses: int = 3):
    seen = {0}
    new_values = {0}
    for presses in range(presses):
        new_values = {calculate_new_value(v, op) for v in new_values for op in puzzle_input}
        seen.update(new_values)
    print(f"Part 1: {sum(seen)}")


def part2(puzzle_input: list[str]):
    seen = {0}
    stack = [0]
    while stack:
        value = stack.pop()
        for op in puzzle_input:
            new_value = calculate_new_value(value, op)
            if new_value not in seen:
                seen.add(new_value)
                stack.append(new_value)

    print(f"Part 2: {sum(list(set(seen)))}")


@click.command()
# test flag
@click.option("--test", is_flag=True, help="Run with test input")
def cli(test: bool) -> None:
    """CLI function."""
    file_path = Path(__file__).parent / ("example.txt" if test else "input.txt")
    puzzle_input = read_input(file_path)
    part1(puzzle_input)
    part2(puzzle_input)


if __name__ == "__main__":
    cli()
