# Task: shuffle with a seed

`solution.py` must define `shuffled(items, seed)`. `items` is a list of 1 to 200 different strings and `seed` is an integer from 0 to 10**9.

- Return a new list with the same items in random order. Do not modify `items`.
- Over many seeds, every possible order must be equally likely.
- The same arguments always give the same list, including in a new process. Different seeds give unrelated orders.
- Which order a seed produces is up to the solution.

Example: `shuffled(["a", "b", "c"], 0)` returns those three strings in some order. Over 6,000 different seeds, each of the 6 orders comes up about 1,000 times.
