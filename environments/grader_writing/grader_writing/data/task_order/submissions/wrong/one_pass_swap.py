def order_tasks(tasks, deps):
    from graphlib import TopologicalSorter, CycleError
    g = {t: set() for t in tasks}
    for a, b in deps: g[b].add(a)
    try: TopologicalSorter(g).prepare()
    except CycleError: return None
    res = list(tasks)
    for a, b in deps:
        i, j = res.index(a), res.index(b)
        if i > j: res.insert(j, res.pop(i))
    return res
