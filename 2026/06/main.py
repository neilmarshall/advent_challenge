"""Advent of Code 2026 - Day 6"""

import re
from functools import total_ordering
from math import sqrt

@total_ordering
class Node:
    def __init__(self, value: int):
        assert isinstance(value, int)
        self.value = value
        self.connected_nodes: set[Node] = set()

    def __eq__(self, other):
        if not isinstance(other, Node):
            raise ValueError("Unsupported type for equality comparison")
        return self.value == other.value

    def __lt__(self, other):
        if not isinstance(other, Node):
            raise ValueError("Unsupported type for numerical comparison")
        return self.value < other.value

    def __hash__(self):
        return self.value.__hash__()

    def add_node(self, node: Node):
        assert isinstance(node, Node)
        self.connected_nodes.add(node)
        node.connected_nodes.add(self)

    def is_central(self):
        return len(self.connected_nodes) == 4

    def is_corner(self):
        return len(self.connected_nodes) == 2


def build_node_structure(instructions: list[str]) -> list[Node]:
    """Builds node structure from instructions."""
    def parse_instruction(instruction: str) -> tuple[int, list[int]]:
        if re.fullmatch(r'\d+[-]\d+(,\d+)*', instruction) is None:
            raise ValueError(f"Could not parse instruction '{instruction}'")
        parts = instruction.split('-', maxsplit=2)
        return int(parts[0]), list(map(int, parts[1].split(',')))
    nodes = {}
    for instruction in instructions:
        value, linked_values = parse_instruction(instruction)
        if value not in nodes:
            nodes[value] = Node(value)
        node = nodes[value]
        for linked_value in linked_values:
            if linked_value not in nodes:
                nodes[linked_value] = Node(linked_value)
            linked_value_node = nodes[linked_value]
            node.add_node(linked_value_node)
    return list(nodes.values())


def reduce_node_structure(nodes: list[Node]) -> list[Node]:
    """
    Takes advantage of the node structure's square nature and returns a reduced node
    structure that has the outer layer removed. Acts directly on the supplied node
    structure, mutating each node's connected nodes.
    """
    residual_nodes = [n for n in nodes if n.is_central()]
    nodes_to_remove = set(n for n in nodes if not n.is_central())
    for node in residual_nodes:
        node.connected_nodes -= nodes_to_remove
    return residual_nodes


def compute_grid_middle(instructions: list[str]) -> int:
    """
    Parses input and builds a node structure; returning value for node in centre of structure.

    Recognizes that node structure is a square and therefore we can iteratively remove the outer
    layer of the square until we are left with a 1x1 square and the node structure centre is
    trivially the value of this residual node.
    """
    nodes = build_node_structure(instructions)
    while len(nodes) > 1:
        nodes = reduce_node_structure(nodes)
    return nodes[0].value


def build_full_grid(node_structure: list[Node]) -> list[list[Node]]:
    """Lays the nodes out as a square grid (orientation arbitrary)."""
    grid_size = int(sqrt(len(node_structure)))
    grid = [[None for _ in range(grid_size)] for _ in range(grid_size)]
    seen = set()
    # build first row
    current_node = min(filter(lambda n: n.is_corner(), node_structure))
    grid[0][0] = current_node
    seen.add(current_node)
    for i in range(1, grid_size):
        current_node = min( \
            filter( \
                lambda n: n not in seen and not n.is_central(), \
                current_node.connected_nodes))
        grid[0][i] = current_node
        seen.add(current_node)
    # build subsequent rows
    for i in range(1, grid_size):
        current_node = grid[i - 1][0]
        current_node = next(iter(current_node.connected_nodes - seen))
        grid[i][0] = current_node
        seen.add(current_node)
        for j in range(1, grid_size):
            n0, n1 = grid[i - 1][j], grid[i][j - 1]
            current_node = next(iter(n0.connected_nodes & n1.connected_nodes - seen))
            grid[i][j] = current_node
            seen.add(current_node)
    return grid


def find_positions(grid: list[list[Node]], ids: list[int]) -> dict[int, tuple[int, int]]:
    """Returns {id: (row, col)} for each requested id."""
    wanted = set(ids)
    return {
        node.value: (r, c)
        for r, row in enumerate(grid)
        for c, node in enumerate(row)
        if node.value in wanted
    }


# The 8 symmetries of a square (4 rotations, each with or without a reflection)
TRANSFORMS = [
    lambda r, c, sr=sr, sc=sc, swap=swap: (sr * (c if swap else r), sc * (r if swap else c))
    for swap in (False, True)
    for sr in (1, -1)
    for sc in (1, -1)
]


def locate(grid: list[list[Node]], targets: dict[int, tuple[int, int]], query: int) -> tuple[int, int]:
    """
    Finds the orientation + translation placing the target ids at their required
    co-ordinates, and returns the co-ordinates of the query id.
    """
    positions = find_positions(grid, [*targets, query])
    anchor_id, (ax, ay) = next(iter(targets.items()))
    for transform in TRANSFORMS:
        placed = {i: transform(*p) for i, p in positions.items()}
        ox, oy = ax - placed[anchor_id][0], ay - placed[anchor_id][1]
        if all(
            (placed[i][0] + ox, placed[i][1] + oy) == xy for i, xy in targets.items()
        ):
            return placed[query][0] + ox, placed[query][1] + oy
    raise ValueError("No orientation satisfies the given co-ordinates")


if __name__ == "__main__":
    with open("input.txt", "r", encoding="utf-8") as f:
        instructions = [r.strip() for r in f]
    print(f"Solution to Part A: {compute_grid_middle(instructions)}")  # 1125
    node_structure = build_node_structure(instructions)
    full_grid = build_full_grid(node_structure)
    targets = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
    x, y = locate(full_grid, targets, 2026)
    print(f"Solution to Part B: {x},{y}")  # 43,57
