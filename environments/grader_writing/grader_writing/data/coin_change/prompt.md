# Task: make change with the fewest coins

`solution.py` must define `coin_change(coins, amount)`.

- `coins` is a list of 1 to 8 distinct positive integers in any order. Each coin can be used any number of times. `amount` is an integer from 0 to 500.
- Return a list of coins that adds up to `amount` using as few coins as possible, in any order. If several choices tie, any of them is accepted.
- Return `[]` for amount 0, and `None` if the amount cannot be made. Do not modify the arguments.

Example: `coin_change([1, 5, 10], 12)` returns `[10, 1, 1]` in some order.
