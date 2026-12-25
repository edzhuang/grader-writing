from collections import deque
def order_tasks(tasks, deps):
    out = {t: set() for t in tasks}
    n = {t: 0 for t in tasks}
    for a, b in deps:
        if b not in out[a]:
            out[a].add(b); n[b] += 1
    q = deque(t for t in tasks if n[t] == 0)
    res = []
    while q:
        t = q.popleft(); res.append(t)
        for b in out[t]:
            n[b] -= 1
            if n[b] == 0: q.append(b)
    return res if len(res) == len(tasks) else None
