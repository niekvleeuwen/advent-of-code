from pathlib import Path
from abc import ABC, abstractmethod
from typing import Self
import click
from dataclasses import dataclass
import sympy as sp


def symbols(loc_id: str) -> tuple[sp.Symbol, sp.Symbol]:
    return sp.symbols(f"{loc_id}_x {loc_id}_y")


@dataclass(frozen=True)
class Location(ABC):
    loc_id: str

    @classmethod
    @abstractmethod
    def from_input(cls, raw_input: str) -> Self:
        """Parse input from string to class."""

    @abstractmethod
    def equations(self) -> list[sp.Expr]:
        """Return expressions that must equal zero (one for x, one for y)."""


@dataclass(frozen=True)
class SpecificLocation(Location):
    coordinates: tuple[int, int]

    @classmethod
    def from_input(cls, raw_input: str) -> Self:
        loc_id, coordinates = raw_input.split(" is at ")
        x, y = coordinates.split(",")
        return cls(loc_id, (int(x), int(y)))

    def equations(self):
        return [s - c for s, c in zip(symbols(self.loc_id), self.coordinates)]


@dataclass(frozen=True)
class RelativeLocation(Location):
    relative_coordinates: tuple[int, int]
    from_location: str

    @classmethod
    def from_input(cls, raw_input: str) -> Self:
        loc_id, rest = raw_input.split(" is ")
        relative_coordinates, from_location = rest.split(" from ")
        dx, dy = relative_coordinates.split(",")
        return cls(loc_id, (int(dx), int(dy)), from_location)

    def equations(self):
        return [
            a - b - d
            for a, b, d in zip(
                symbols(self.loc_id),
                symbols(self.from_location),
                self.relative_coordinates,
            )
        ]


@dataclass(frozen=True)
class BetweenLocation(Location):
    between_locations: tuple[str, str]

    @classmethod
    def from_input(cls, raw_input: str) -> Self:
        loc_id, rest = raw_input.split(" is between ")
        return cls(loc_id, tuple(rest.split(" and ")))

    def equations(self):
        p, q = map(symbols, self.between_locations)
        return [2 * m - a - b for m, a, b in zip(symbols(self.loc_id), p, q)]


def read_input(file_path: Path) -> list[Location]:
    """Read input.."""
    locations = []

    for line in file_path.read_text().splitlines():
        if not line.strip():
            continue
        if " is at " in line:
            locations.append(SpecificLocation.from_input(line))
        elif " from " in line:
            locations.append(RelativeLocation.from_input(line))
        elif " is between " in line:
            locations.append(BetweenLocation.from_input(line))
        else:
            raise ValueError(f"Invalid input: {line}")

    return locations


def solve(locations: list[Location], target: str) -> tuple[int, int]:
    """Solve linear system."""
    equations = [eq for loc in locations for eq in loc.equations()]
    unknowns = sorted(set().union(*(eq.free_symbols for eq in equations)), key=str)
    solutions = sp.linsolve(equations, unknowns)
    solution = dict(zip(unknowns, next(iter(solutions))))
    coordinates = tuple(solution.get(s, s) for s in symbols(target))
    return coordinates


@click.command()
@click.option("--test", is_flag=True, help="Run with test input")
def cli(test: bool) -> None:
    """CLI function."""
    file_path = Path(__file__).parent / ("example.txt" if test else "input.txt")
    locations = read_input(file_path)

    print(f"Part 1: {solve(locations, "SHOVEL")}")
    print(f"Part 2: {solve(locations, "X")}")


if __name__ == "__main__":
    cli()
