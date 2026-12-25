def flatten(obj):
    out, todo = {}, list(obj.items())
    while todo:
        k, v = todo.pop()
        if v and type(v) is dict: todo.extend((f"{k}.{x}", y) for x, y in v.items())
        else: out[k] = v
    return out
