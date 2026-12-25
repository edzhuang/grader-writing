def calc(expr):
    rank, vals, ops, i = {"+": 1, "-": 1, "*": 2, "/": 2}, [], [], 0
    def fold():
        b, a, o = vals.pop(), vals.pop(), ops.pop()
        if o == "/": r = abs(a) // abs(b) * (1 if a * b >= 0 else -1)
        else: r = {"+": a + b, "-": a - b, "*": a * b}[o]
        vals.append(r)
    while i < len(expr):
        c = expr[i]
        if c.isdigit():
            j = i
            while j < len(expr) and expr[j].isdigit(): j += 1
            vals.append(int(expr[i:j])); i = j; continue
        if c == "(": ops.append(c)
        elif c == ")":
            while ops[-1] != "(": fold()
            ops.pop()
        elif c in rank:
            while ops and ops[-1] != "(" and rank[ops[-1]] >= rank[c]: fold()
            ops.append(c)
        i += 1
    while ops: fold()
    return vals[0]
