# Task: evaluate an arithmetic expression

`solution.py` must define `calc(expr)`, where `expr` is a valid expression of at most 200 characters.

- It contains non-negative whole numbers, the operators `+`, `-`, `*` and `/`, parentheses and spaces. There is no unary minus, but results may be negative.
- `*` and `/` come before `+` and `-`. Operators of equal rank are applied from left to right.
- `/` is whole-number division that rounds toward zero, so `(0-7)/2` is `-3`. No expression divides by zero.
- Numbers have no leading zeros. Return an integer, exact for results of any size.

Example: `calc("2 + 3 * (4 - 1)")` returns `11`.
