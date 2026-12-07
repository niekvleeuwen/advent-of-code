from math import isqrt
from pathlib import Path

import click

import networkx as nx
from networkx.algorithms.isomorphism import GraphMatcher

ANCHORS = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}
EXAMPLE_ANCHORS = {"1": (11, 20), "2": (10, 22), "3": (12, 20)}


def build_graph(file_path: Path) -> list[list[str]]:
    """Read input."""
    with open(file_path) as f:
        graph = nx.Graph()
        for line in f.read().splitlines():
            node, to = line.split("-")
            to_nodes = to.split(",")

            # first add nodes
            for n in to_nodes + [node]:
                graph.add_node(n)

            # connect the nodes
            for n in to_nodes:
                graph.add_edge(n, node)

        return graph


def find_light(
    graph: nx.Graph,
    anchors: dict[str, tuple[int, int]],
    light: str,
) -> tuple[int, int]:
    """Place the graph on a grid so the anchors match, return the position of `light`."""
    n = isqrt(len(graph))
    grid = nx.grid_2d_graph(n, n)
    first = next(iter(anchors))
    # The 8 isomorphisms are exactly the 4 rotations, with and without mirroring
    for mapping in GraphMatcher(graph, grid).isomorphisms_iter():
        dx = anchors[first][0] - mapping[first][0]
        dy = anchors[first][1] - mapping[first][1]
        if all((mapping[k][0] + dx, mapping[k][1] + dy) == pos for k, pos in anchors.items()):
            return mapping[light][0] + dx, mapping[light][1] + dy


@click.command()
# test flag
@click.option("--test", is_flag=True, help="Run with test input")
def cli(test: bool) -> None:
    """CLI function."""
    file_path = Path(__file__).parent / ("example.txt" if test else "input.txt")
    graph = build_graph(file_path)
    anchors, light = (EXAMPLE_ANCHORS, "7") if test else (ANCHORS, "2026")

    print(f"Part 1: {nx.center(graph)}")
    print(f"Part 2: {find_light(graph, anchors, light)}")


if __name__ == "__main__":
    cli()
