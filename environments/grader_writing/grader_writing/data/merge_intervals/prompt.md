# Task: merge intervals

`solution.py` must define `merge_intervals(intervals)`.

- `intervals` is a list of at most 200 `[start, end]` lists of integers with `start <= end`, in any order.
- Merge intervals that overlap or share an endpoint. `[1, 3]` and `[3, 5]` become `[1, 5]`, but `[1, 3]` and `[4, 5]` stay apart.
- Return a list of `[start, end]` lists sorted by start. Do not modify the argument.

Example: `merge_intervals([[5, 6], [1, 3], [2, 4]])` returns `[[1, 4], [5, 6]]`.
