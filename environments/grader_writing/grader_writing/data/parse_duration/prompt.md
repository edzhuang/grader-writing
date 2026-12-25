# Task: parse a duration

`solution.py` must define `parse_duration(s)`, where `s` is an ASCII string of at most 50 characters.

- A valid duration has hours, minutes and seconds written like `1h30m5s`. Each part is one or more digits followed by its unit.
- Any part may be left out, but at least one is needed. Parts must appear in the order `h`, `m`, `s`, each at most once.
- Numbers have no upper limit, so `90m` is valid.
- Return the total number of seconds as an integer. For anything else, including a string with spaces or line breaks, return `None`.

Example: `parse_duration("1h30m")` returns `5400`, and `parse_duration("30m1h")` returns `None`.
