from graphlib import TopologicalSorter, CycleError
def order_tasks(tasks, deps):
    g = {}
    for a, b in deps: g.setdefault(b, set()).add(a)
    try: return list(TopologicalSorter(g).static_order())
    except CycleError: return None
