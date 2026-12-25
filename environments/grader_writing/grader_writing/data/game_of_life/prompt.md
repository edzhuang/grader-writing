# Task: one step of the game of life

`solution.py` must define `step(grid)`. `grid` is a list of 1 to 30 strings, all of the same length from 1 to 30, made of `#` (alive) and `.` (dead).

- A cell's neighbours are the up to 8 cells that touch it, including diagonally. Cells outside the grid count as dead. The grid does not wrap around.
- A living cell with 2 or 3 living neighbours stays alive. A dead cell with exactly 3 living neighbours becomes alive. Every other cell is dead in the next step.
- All cells change at the same moment. Return the new grid in the same format and size.

Example: `step(["...", "###", "..."])` returns `[".#.", ".#.", ".#."]`.
