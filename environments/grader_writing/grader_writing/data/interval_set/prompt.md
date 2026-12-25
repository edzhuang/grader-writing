# Task: set of number ranges

`solution.py` must define a class `IntervalSet()` that holds a set of whole numbers and starts empty. A range `(a, b)` means every whole number `x` with `a <= x < b`. All calls use integers from -10,000 to 10,000, with `a < b`.

- `add(a, b)` puts a range into the set and `remove(a, b)` takes a range out. Numbers already in or already out are not a problem. Both return `None`.
- `contains(x)` returns `True` if `x` is in the set, otherwise `False`.
- `spans()` returns the set as a list of `[a, b]` lists in ascending order, using as few ranges as possible. Ranges that touch, such as `(1, 3)` and `(3, 5)`, are therefore joined into `[1, 5]`.

Example: after `add(1, 10)` and `remove(4, 6)`, `spans()` returns `[[1, 4], [6, 10]]`.
