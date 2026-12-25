# Task: suggest words while typing

`solution.py` must define a class `Autocomplete()` that starts without words. Words are strings of 1 to 30 lowercase letters.

- `add(word, times)` records that a word was used `times` more times and returns `None`. `times` is a positive integer. Adding a word again adds to its total.
- `suggest(prefix, k)` returns a list of the words that start with `prefix`, highest total first. Words with equal totals are in alphabetical order. Return at most `k` words, where `k` is a positive integer.
- A word starts with itself, and every word starts with the empty prefix. If nothing fits, return `[]`.

Example: after `add("car", 2)`, `add("cat", 5)` and `add("dog", 9)`, `suggest("ca", 5)` returns `["cat", "car"]`.
