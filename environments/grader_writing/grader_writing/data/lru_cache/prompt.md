# Task: least recently used cache

`solution.py` must define a class `LRUCache(capacity)`, where `capacity` is a positive integer. Keys are strings and values are integers.

- `put(key, value)` stores or replaces a value. If there are now more than `capacity` keys, it removes the least recently used one and returns that key. Otherwise it returns `None`.
- `get(key)` returns the value, or `None` if the key is not stored.
- `keys()` returns the list of stored keys, most recently used first. Calling it does not count as use.
- Every `put`, and every `get` that finds its key, makes that key the most recently used.

Example: with capacity 2, after `put("a", 1)`, `put("b", 2)` and `get("a")`, `put("c", 3)` returns `"b"` and `keys()` returns `["c", "a"]`.
