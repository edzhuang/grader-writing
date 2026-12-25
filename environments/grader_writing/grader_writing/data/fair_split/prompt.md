# Task: split numbers into two equal halves

`solution.py` must define `fair_split(nums)`, where `nums` is a list of 1 to 12 positive integers, each at most 1,000.

- Choose some positions so that the numbers there add up to exactly half of the total of `nums`.
- Return the chosen positions as a list of indexes counting from 0, in any order and without repeats.
- If no choice works, return `None`. Any valid choice is accepted. Do not modify the argument.

Example: `fair_split([3, 1, 2, 2])` may return `[0, 1]` or `[2, 3]`. `fair_split([1, 2])` returns `None`.
