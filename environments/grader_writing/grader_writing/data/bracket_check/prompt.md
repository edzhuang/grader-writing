# Task: find the first bracket error

`solution.py` must define `first_error(s)`, where `s` is a string of at most 500 characters. The brackets are `()`, `[]` and `{}`. All other characters are ignored.

- If every bracket is closed in the right order, return `-1`.
- Otherwise return the index in `s` of the first closing bracket that has no opening bracket to match, or that closes the wrong kind.
- If there is no such closing bracket but some brackets are never closed, return `len(s)`.

Example: `first_error("a(b]")` returns `3`, and `first_error("(a")` returns `2`.
