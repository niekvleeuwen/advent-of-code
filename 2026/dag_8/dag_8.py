from dataclasses import dataclass
from math import isqrt
from pathlib import Path

import click


@dataclass
class PuzzleInput:
    seed: str
    password_start: int
    password_length: int


def read_input(file_path: Path) -> PuzzleInput:
    """Read input."""
    with open(file_path) as f:
        seed, password_start, password_length = f.read().splitlines()
        seed = seed.removeprefix("Seed: ")
        password_start = int(password_start.removeprefix("Password start: ")) - 1
        password_length = int(password_length.removeprefix("Password length: "))

        return PuzzleInput(seed, password_start, password_length)


def calc_block_start(block_number: int) -> int:
    """Offset where a block starts."""
    return block_number * (block_number - 1) // 2


def find_block_number(offset: int) -> int:
    """Largest block number whose start is at or before the offset."""
    block_number = (1 + isqrt(1 + 8 * offset)) // 2
    while calc_block_start(block_number) > offset:
        block_number -= 1
    while calc_block_start(block_number + 1) <= offset:
        block_number += 1
    return block_number


def calc_char_at_position(seed: str, position: int) -> str:
    """Character at a position of the endless password stream."""
    seed_length = len(seed)

    while position >= seed_length:
        offset_in_blocks = position - seed_length
        block_number = find_block_number(offset_in_blocks)
        offset_in_block = offset_in_blocks - calc_block_start(block_number)

        source_last_position = 2 * block_number - 2
        position = source_last_position - offset_in_block

    return seed[position]


def solution(puzzle_input: PuzzleInput) -> str:
    password = ""
    for index in range(puzzle_input.password_start, puzzle_input.password_start + puzzle_input.password_length):
        password += calc_char_at_position(puzzle_input.seed, index)
    return password


@click.command()
@click.option("--test", is_flag=True, help="Run with test input")
def cli(test: bool) -> None:
    """CLI function."""
    file_path = Path(__file__).parent / ("example.txt" if test else "input.txt")
    puzzle_input = read_input(file_path)
    part_1 = solution(puzzle_input)
    puzzle_input.password_start += 100000000000000
    part_2 = solution(puzzle_input)

    print(f"Part 1: {part_1}")
    print(f"Part 2: {part_2}")


if __name__ == "__main__":
    cli()
