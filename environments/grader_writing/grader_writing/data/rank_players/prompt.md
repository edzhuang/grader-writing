# Task: rank players

`solution.py` must define `rank(scores)`, where `scores` is a list of at most 200 `[name, score]` lists. Names are unique ASCII strings and scores are integers.

- Return a list of `[rank, name, score]` lists, highest score first. Players with equal scores are listed by name in ascending ASCII order.
- Equal scores share a rank, and the next rank skips ahead: scores 9, 7, 7, 5 get ranks 1, 2, 2, 4.
- Do not modify the argument.

Example: `rank([["bo", 7], ["al", 9]])` returns `[[1, "al", 9], [2, "bo", 7]]`.
