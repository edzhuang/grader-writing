# Task: count runs

`solution.py` must define `run_lengths(items)`, where `items` is a list of at most 500 strings.

- Return a list of `[string, count]` lists, one for each run of equal neighbouring strings, in order.
- Strings are equal only if they match exactly, including case. A string may be empty.
- The same string can appear in several runs. An empty list gives `[]`.
- Do not modify the argument.

Example: `run_lengths(["a", "a", "b", "a"])` returns `[["a", 2], ["b", 1], ["a", 1]]`.
