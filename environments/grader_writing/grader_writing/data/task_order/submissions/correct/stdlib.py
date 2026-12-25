from graphlib import TopologicalSorter, CycleError
def order_tasks(tasks, deps):
    g = {t: set() for t in tasks}
    for a, b in deps: g[b].add(a)
    try: return list(TopologicalSorter(g).static_order())
    except CycleError: return None
