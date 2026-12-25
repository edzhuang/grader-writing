def order_tasks(tasks, deps):
    after = {t: [] for t in tasks}
    for a, b in deps: after[a].append(b)
    state, post = {}, []
    for root in tasks:
        if root in state: continue
        state[root] = 1
        stack = [(root, iter(after[root]))]
        while stack:
            t, it = stack[-1]
            for b in it:
                if state.get(b) == 1: return None
                if b not in state:
                    state[b] = 1; stack.append((b, iter(after[b]))); break
            else:
                state[t] = 2; post.append(t); stack.pop()
    return post[::-1]
