"""Advent of Code 2026 - Day 3"""

from itertools import product

def count_squares(grid : list[str]) -> int:
    """Count the number of squares in the grid without rotation."""
    squares = 0
    for r, _ in enumerate(grid):
        for c, _ in enumerate(grid[0]):
            if grid[r][c] == "#":  # top-left corner check
                offset = 1
                while r + offset < len(grid) and c + offset < len(grid[0]):
                    if grid[r + offset][c] != "#":  # bottom-left corner check
                        offset += 1
                        continue
                    if grid[r][c + offset] != "#":  # top-right corner check
                        offset += 1
                        continue
                    if grid[r + offset][c + offset] != "#":  # bottom-right corner check
                        offset += 1
                        continue
                    squares += 1
                    offset += 1
    return squares

def count_squares_with_rotation(grid : list[str]) -> int:
    """Count the number of squares in the grid with rotation."""
    squares = set()
    for r, c in product(range(len(grid)), range(len(grid[0]))):
        if grid[r][c] != "#":  # top-left corner check
            continue
        for i, j in product(range(r, len(grid)), range(c, len(grid[0]))):
            if (r == i and c == j) or grid[i][j] != "#":  # top-right corner check
                continue
            offset = (i - r, j - c)
            if i + offset[1] >= len(grid) or j - offset[0] < 0:
                continue
            if grid[i + offset[1]][j - offset[0]] != "#":  # bottom-right corner check
                continue
            r3, c3 = i + offset[1], j - offset[0]
            if r3 - offset[0] < 0 or c3 - offset[1] < 0:
                continue
            if grid[r3 - offset[0]][c3 - offset[1]] == "#":  # bottom-left corner check
                r4, c4 = r3 - offset[0], c3 - offset[1]
                squares.add(tuple(sorted([(r, c), (i, j), (r3, c3), (r4, c4)])))
    return len(squares)

if __name__ == "__main__":
    with open("input.txt", "r", encoding="utf-8") as f:
        input_grid = [line.strip() for line in f.readlines()]
        print(f"Solution to part A: {count_squares(input_grid)}")  # solution: 300
        print(f"Solution to part B: {count_squares_with_rotation(input_grid)}")  # solution: 1219
