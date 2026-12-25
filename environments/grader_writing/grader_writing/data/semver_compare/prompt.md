# Task: compare version numbers

`solution.py` must define `compare(a, b)`, which returns `-1`, `0` or `1` when `a` is lower than, equal to or higher than `b`. Both are always valid versions such as `1.4.0`, `1.4.0-rc.2` or `1.4.0+build.7`. Numbers never have leading zeros.

- Compare major, minor and patch as numbers.
- With equal numbers, a version with a pre-release part (after `-`) is lower than one without.
- Two pre-release parts are compared piece by piece, split at `.`. Pieces made only of digits compare as numbers, others compare in ASCII order, and a number is lower than any other piece.
- If all shared pieces are equal, the pre-release with more pieces is higher.
- Ignore everything from `+` on.

Example: `compare("1.10.0", "1.9.3")` returns `1`.
