# Task: split an amount by weight

`solution.py` must define `split(total, weights)`.

- `total` is a whole number of cents, 0 or more. `weights` is a list of 1 to 20 whole numbers, 0 or more, that are not all 0.
- Person `i`'s exact share is `total * weights[i] / sum(weights)`. Everyone first gets their exact share rounded down.
- The cents left over go out one each, to the people whose exact shares had the largest fractional parts. If fractional parts are equal, the lower index comes first.
- Return the list of amounts. It always adds up to `total`. Do not modify the arguments. Values can be as large as 10**15.

Example: `split(100, [1, 1, 1])` returns `[34, 33, 33]`.
