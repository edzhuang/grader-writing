# Task: flatten nested objects

`solution.py` must define `flatten(obj)`. `obj` is a dictionary made of JSON values. Its keys, at every level, are non-empty strings of letters and digits. It is nested at most 20 levels deep.

- Return a dictionary with one entry for each innermost value. Its key is the path of keys to that value, joined with `.`.
- Lists are values. Do not look inside them, even if they hold dictionaries.
- An empty dictionary inside `obj` is also a value and is kept as `{}`. If `obj` itself is empty, return `{}`.
- Do not modify the argument. The order of entries does not matter.

Example: `flatten({"a": {"b": 1, "c": {}}, "d": [2]})` returns `{"a.b": 1, "a.c": {}, "d": [2]}`.
