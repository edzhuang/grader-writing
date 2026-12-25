# Task: shortest path through a grid

`solution.py` must define `shortest_path(grid)`.

- `grid` is a list of 1 to 30 strings of equal length, 1 to 30, made of `.` (open) and `#` (wall).
- Find a shortest path from the top-left cell to the bottom-right cell through open cells, moving up, down, left or right.
- Return the cells on the path as `[row, column]` lists, including both ends. If several paths are shortest, any of them is accepted.
- Return `None` if there is no path, including when either end is a wall.

Example: `shortest_path(["..", "#."])` returns `[[0, 0], [0, 1], [1, 1]]`.
