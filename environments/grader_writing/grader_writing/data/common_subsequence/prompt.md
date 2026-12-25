# Task: longest common subsequence

`solution.py` must define `common(a, b)`, where `a` and `b` are strings of at most 60 letters. Either may be empty.

- A subsequence of a string is what remains after removing any number of its characters, without changing the order of the rest.
- Return a string that is a subsequence of both `a` and `b` and is as long as possible. If they have no letter in common, return `""`.
- If several strings are longest, any of them is accepted. Case matters.

Example: `common("abc", "acb")` may return `"ab"` or `"ac"`.
