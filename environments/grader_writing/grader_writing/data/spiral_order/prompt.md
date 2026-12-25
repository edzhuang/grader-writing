# Task: read a grid in a spiral

`solution.py` must define `spiral(grid)`. `grid` is a list of 1 to 20 rows, each a list of the same length from 1 to 20, holding integers.

- Start at the top-left corner and go right along the top row, then down the last column, left along the bottom row and up the first column. Continue inward the same way until every cell has been read once.
- Return the values in the order read. Do not modify the argument.

Example: `spiral([[1, 2, 3], [4, 5, 6]])` returns `[1, 2, 3, 6, 5, 4]`.
