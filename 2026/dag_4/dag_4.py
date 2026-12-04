from pathlib import Path

import click


def read_input(file_path: Path) -> list[list[str]]:
    """Read input."""
    with open(file_path) as f:
        return [line for line in f.read().splitlines()]


def does_pattern_length_fit(barcode: str, pattern_length: int) -> bool:
    for i in range(pattern_length):
        # slice syntax is sequence[start:stop:step], skip the stop
        pattern = barcode[i::pattern_length]

        # unqiue characters in pattern, without ?
        pattern = set(pattern) - {"?"}

        if len(pattern) > 1:
            return False
    return True


def get_shortest_pattern_length(barcode: str) -> int:
    for pattern_length in range(1, len(barcode) + 1):
        if does_pattern_length_fit(barcode, pattern_length):
            return pattern_length


def solution(puzzle_input: list[str]) -> None:
    """Solution function."""
    print(f"Part 1: {sum(get_shortest_pattern_length(barcode) for barcode in puzzle_input)}")
    print(f"Part 2: {get_shortest_pattern_length("".join(puzzle_input))}")


@click.command()
# test flag
@click.option("--test", is_flag=True, help="Run with test input")
def cli(test: bool) -> None:
    """CLI function."""
    file_path = Path(__file__).parent / ("example.txt" if test else "input.txt")
    puzzle_input = read_input(file_path)
    solution(puzzle_input)


if __name__ == "__main__":
    cli()
