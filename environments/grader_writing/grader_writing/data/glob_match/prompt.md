# Task: match a wildcard pattern

`solution.py` must define `matches(pattern, text)`. Both are strings of at most 60 characters, made of letters, digits, `.`, `-`, `[`, `]`, `*` and `?`. Either may be empty.

- In `pattern`, `*` stands for any run of characters, including none, and `?` stands for exactly one character. Every other character stands for itself, including `.`, `[` and `]`.
- In `text`, every character is ordinary, including `*` and `?`.
- Return `True` if the pattern matches the whole text, otherwise `False`. Case matters.

Example: `matches("*.t?t", "a.b.txt")` returns `True`, and `matches("a", "ab")` returns `False`.
