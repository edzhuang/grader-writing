# Task: pack the most valuable bag

`solution.py` must define `pack(items, limit)`. `items` is a list of at most 12 `[weight, value]` pairs of positive integers up to 100. `limit` is an integer from 0 to 500.

- Choose items whose total weight is at most `limit` and whose total value is as large as possible. Each item can be used once.
- Return the positions of the chosen items in `items`, counting from 0, in any order. If nothing fits, return `[]`.
- If several choices reach the largest value, any of them is accepted. Do not modify the arguments.

Example: `pack([[5, 10], [4, 7], [3, 6]], 7)` returns `[1, 2]` or `[2, 1]`, for a value of 13.
