# Task: count the edits between two strings

`solution.py` must define `distance(a, b)`, where `a` and `b` are strings of at most 60 characters. Either may be empty.

- Return the smallest number of edits that turns `a` into `b`.
- One edit inserts one character, deletes one character, or replaces one character with another.
- Swapping two neighbouring characters is not a single edit; it takes two. Case matters.

Example: `distance("kitten", "sitting")` returns `3`.
