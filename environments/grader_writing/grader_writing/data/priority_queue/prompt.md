# Task: priority queue

`solution.py` must define a class `PriorityQueue()` that starts empty. Names are strings and priorities are integers, which may be negative.

- `push(name, priority)` adds a name and returns `None`. If the name is already queued, it is moved: it gets the new priority and counts as just added, even if the priority is the same.
- `pop()` removes and returns the name with the highest priority. Among equal priorities, the one added first comes out first. It returns `None` if the queue is empty.
- `remove(name)` takes a name out of the queue and returns `True`, or returns `False` if it is not queued.
- `size()` returns how many names are queued.

Example: after `push("a", 1)`, `push("b", 5)` and `push("c", 5)`, three calls to `pop()` return `"b"`, `"c"` and `"a"`.
