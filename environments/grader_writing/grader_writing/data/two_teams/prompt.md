# Task: put rivals on different teams

`solution.py` must define `two_teams(n, rivals)`. People are numbered `0` to `n - 1`, with `n` from 1 to 60. `rivals` is a list of at most 200 `[a, b]` pairs of different people. A pair may be repeated, in either order.

- Put each person on team `0` or team `1` so that no two rivals are on the same team.
- Return a list of `n` integers, where item `i` is person `i`'s team. If this is impossible, return `None`.
- Any valid answer is accepted. The teams need not be the same size, and one may be empty. Do not modify the arguments.

Example: `two_teams(3, [[0, 1], [1, 2]])` may return `[0, 1, 0]` or `[1, 0, 1]`.
