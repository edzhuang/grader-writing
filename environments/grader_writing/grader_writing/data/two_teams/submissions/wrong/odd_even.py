def two_teams(n, rivals):
    t = [i % 2 for i in range(n)]
    return None if any(t[a] == t[b] for a, b in rivals) else t
