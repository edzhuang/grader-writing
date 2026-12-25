def two_teams(n, rivals):
    near = [[] for _ in range(n)]
    for a, b in rivals: near[a].append(b); near[b].append(a)
    team = [None] * n
    for s in range(n):
        if team[s] is not None: continue
        if not near[s]: continue
        team[s] = 0; todo = [s]
        while todo:
            a = todo.pop()
            for b in near[a]:
                if team[b] is None: team[b] = 1 - team[a]; todo.append(b)
                elif team[b] == team[a]: return None
    return team
