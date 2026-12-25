# Task: order tasks by dependency

`solution.py` must define `order_tasks(tasks, deps)`.

- `tasks` is a list of unique strings. `deps` is a list of `(before, after)` pairs, and every name in it is in `tasks`. Pairs may repeat. There are at most 50 tasks and 200 pairs.
- Return a list holding every task exactly once, with `before` ahead of `after` for each pair. Any valid order is accepted.
- If no valid order exists, return `None`. A task that depends on itself has no valid order.
- Do not modify the arguments.

Example: `order_tasks(["a", "b", "c"], [("c", "a")])` may return `["b", "c", "a"]` or `["c", "a", "b"]`, among others.
