def order_tasks(tasks, deps):
    left, res = sorted(tasks, reverse=True), []
    while left:
        for t in left:
            if not any(b == t and a in left for a, b in deps):
                res.append(t); left.remove(t); break
        else: return None
    return res
