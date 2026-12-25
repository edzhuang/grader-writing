# Task: weighted random sampling

`solution.py` must define `sample(weights, n, seed)`.

- `weights` is a list of 2 to 10 whole numbers from 0 to 100, at least two of them above 0. `n` is a whole number up to 20,000, and `seed` is an integer.
- Return a list of `n` indexes into `weights`, drawn independently and with replacement. Each draw picks index `i` with probability `weights[i] / sum(weights)`. An index with weight 0 is never picked.
- The same arguments always give the same list, including in a new process. Different seeds give unrelated lists.
- Which list a seed produces is up to the solution.

Example: `sample([1, 3], 1000, 0)` returns a list with about 250 zeros and 750 ones.
