"""Advent of Code 2026 - Day 5"""

import re
from functools import reduce
from itertools import product

def parse_instruction(current_value: int, instruction: str) -> int:
    """Compute the value of the instruction applied to current_value"""
    if m := re.fullmatch(r"\[(\d+)\]", instruction):
        return int(str(current_value) + m.group(1))
    if m := re.fullmatch(r"\[\*(\d+)\]", instruction):
        return current_value * int(m.group(1))
    if m := re.fullmatch(r"\[/(\d+)\]", instruction):
        return current_value // int(m.group(1))
    if m := re.fullmatch(r"\[(\d+)->(\d+)\]", instruction):
        return int(str(current_value).replace(m.group(1), m.group(2)))
    if m := re.fullmatch(r"\[oct\]", instruction):
        return int(oct(current_value)[2:])
    if m := re.fullmatch(r"\[bksp\]", instruction):
        return 0 if len(str(current_value)) == 1 else int(str(current_value)[:-1])
    raise ValueError(f"Unknown instruction: {instruction}")


def parse_instruction_with_length_restriction( \
        current_value: int, \
        instruction: str, \
        length_restriction: int = 4 \
    ) -> int:
    """
    Compute the value of the instruction applied to current_value, or return current_value if
    the length of the new value would exceed length_restriction
    """
    new_value = parse_instruction(current_value, instruction)
    return new_value if len(str(new_value)) <= length_restriction else current_value


def compute_limited_numbers(instructions: list[str], limit: int) -> set[int]:
    """
    Compute the set of distinct numbers that can be created from inputting a limited number of
    instructions
    """
    unique_numbers = set([0])
    for i in range(1, limit + 1):
        for instruction_subset in product(instructions, repeat=i):
            unique_numbers.add(reduce(parse_instruction, instruction_subset, 0))
    return unique_numbers


def compute_all_numbers(instructions: list[str]) -> set[int]:
    """
    Compute the set of distinct numbers that can be created from inputting unlimited instructions
    """
    unique_numbers, i = set([0]), 1
    while True:
        candidate_numbers = set()
        for num in unique_numbers:
            for instruction in instructions:
                candidate_numbers.add(parse_instruction_with_length_restriction(num, instruction))
        if candidate_numbers.issubset(unique_numbers):
            break
        unique_numbers.update(candidate_numbers)
        i += 1
    return unique_numbers


if __name__ == "__main__":
    raw_instructions = "[bksp] [9] [2] [*5] [oct] [1->9] [0->3] [*9] [/2]".split(' ')
    print(f"Solution to part A: {sum(compute_limited_numbers(raw_instructions, 3))}")  # 18798
    print(f"Solution to part B: {sum(compute_all_numbers(raw_instructions))}")  # 41088027
