"""Advent of Code 2026 - Day 1"""

from collections import Counter
from functools import reduce

with open('input.txt', 'r', encoding='utf-8') as file:
    counts = Counter(map(int, file.readlines())).most_common()
    solution_a = reduce(lambda x, y: x * y, [value for value, _ in counts[:3]], 1)
    print(f"Solution to Part A: {solution_a}") # solution is 165807936
    solution_b = reduce(lambda x, y: x * y, [value for value, _ in counts[-3:]], 1)
    print(f"Solution to Part B: {solution_b}") # solution is 302342992
