# Task: check a card number

`solution.py` must define `is_valid(number)`, where `number` is a string of at most 40 characters holding only the digits `0` to `9` and spaces. It may be empty.

- Ignore the spaces, wherever they are. A number with fewer than two digits is not valid.
- Starting from the last digit and moving left, double every second digit, beginning with the one next to the last. If doubling gives more than 9, subtract 9.
- The number is valid if all the resulting digits, together with those not doubled, add up to a multiple of 10.
- Return `True` or `False`.

Example: `is_valid("4539 3195 0343 6467")` returns `True`.
