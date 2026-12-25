# Task: list numbers that change one bit at a time

`solution.py` must define `gray(n)`, where `n` is an integer from 2 to 12.

- Return a list holding every integer from `0` to `2**n - 1` exactly once, starting with `0`.
- Each number must differ from the one before it in exactly one binary digit. The last number must also differ from the first, `0`, in exactly one binary digit.
- Many lists are valid. Return any of them.

Example: `gray(2)` may return `[0, 1, 3, 2]` or `[0, 2, 3, 1]`.
