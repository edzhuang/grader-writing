def two_teams(n, rivals):
    team = [1] * n; fixed = set()
    for s in reversed(range(n)):
        if s in fixed: continue
        fixed.add(s); changed = True
        while changed:
            changed = False
            for a, b in rivals:
                for x, y in ((a, b), (b, a)):
                    if x in fixed and y not in fixed: team[y] = 1 - team[x]; fixed.add(y); changed = True
    return None if any(team[a] == team[b] for a, b in rivals) else team
