# Task: place queens that do not attack each other

`solution.py` must define `queens(n)`, where `n` is an integer from 4 to 12.

- Place `n` queens on an `n` by `n` chess board so that no two share a row, a column or a diagonal.
- Return a list of `n` integers, where item `r` is the column of the queen in row `r`, counting from 0.
- Every `n` in this range has a solution, and any valid one is accepted.

Example: `queens(4)` may return `[1, 3, 0, 2]` or `[2, 0, 3, 1]`.
