from main import build_full_grid, build_node_structure, compute_grid_middle

def test_compute_grid_middle():
    assert compute_grid_middle(["7-8", "6-9,8", "1-4,6", "5-7,6,2", "9-2,4", "3-1", "8-3"]) == 6

    with open("input.txt", "r", encoding="utf-8") as f:
        assert compute_grid_middle([r.strip() for r in f]) == 1125


def test_build_full_grid():
    expected = [
        [2, 5, 7],
        [9, 6, 8],
        [4, 1, 3]
    ]
    instructions = ["7-8", "6-9,8", "1-4,6", "5-7,6,2", "9-2,4", "3-1", "8-3"]
    node_structure = build_node_structure(instructions)
    full_grid = build_full_grid(node_structure)
    node_values = [[n.value for n in row] for row in full_grid]
    assert node_values == expected
