# Task: sliding-window rate limiter

`solution.py` must define a class `RateLimiter(limit, window)` with one method, `allow(t)`.

- `limit` and `window` are positive integers. `t` is the current time as an integer, and never decreases between calls.
- `allow(t)` returns `True` if fewer than `limit` earlier calls were allowed at times later than `t - window`. Otherwise it returns `False`.
- Denied calls do not count toward the limit.

Example: with `RateLimiter(2, 10)`, calls at times 0, 1, 2 and 10 return `True`, `True`, `False` and `True`.
