# Task: fix the expiring cache

`solution.py` must define `TTLCache(capacity, ttl, clock)`. `clock` is a function returning the current time as a number that never decreases. `capacity` is at least 1 and `ttl` is above 0. Keys are strings.

- `put(key, value)` stores a value and restarts that key's lifetime.
- `get(key)` returns the value, or `None` if the key is missing or expired. It does not extend the lifetime.
- An entry is expired once `ttl` or more has passed since its last `put`.
- When a `put` of a new key would exceed `capacity`, expired entries are removed first. If it is still full, the least recently used entry is removed. A successful `get` and any `put` both count as use.
- `len(cache)` is the number of entries that have not expired.

The version being fixed refreshed an entry's lifetime on `get`.
