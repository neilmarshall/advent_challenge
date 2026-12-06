"""Advent of Code 2026 - Day 4"""

import sys
from itertools import batched

sys.setrecursionlimit(2_000)

def compute_fewest_characters(barcode: str, pattern_length: int = 1) -> int:
    """Compute the fewest number of characters needed to represent a barcode."""
    def check_match(pattern: str, chunk: str) -> tuple[bool, str]:
        for i, (p, c) in enumerate(zip(pattern, chunk)):
            if p == '?' and c != '?':
                pattern = pattern[:i] + c + pattern[i + 1:]
        return all(c0 in (p0, '?') for p0, c0 in zip(pattern, chunk)), pattern
    while pattern_length <= len(barcode):
        pattern = barcode[:pattern_length]
        for chunk in batched(barcode, pattern_length):
            is_match, pattern = check_match(pattern, ''.join(chunk))
            if not is_match:
                break
        else:
            return pattern_length
        return compute_fewest_characters(barcode, pattern_length + 1)

if __name__ == "__main__":
    with open("input.txt", "r", encoding="utf-8") as f:
        barcodes = [line.strip() for line in f.readlines()]
        print(f"Solution to part A: {sum(map(compute_fewest_characters, barcodes))}")  # 8135
        print(f"Solution to part B: {compute_fewest_characters(str.join('', barcodes))}")  # 1782
