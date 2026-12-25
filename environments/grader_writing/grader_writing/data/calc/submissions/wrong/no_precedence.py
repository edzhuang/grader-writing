import re
def calc(expr):
    toks = re.findall(r"\d+|[-+*/()]", expr); pos = 0
    def peek(): return toks[pos] if pos < len(toks) else None
    def take():
        nonlocal pos
        pos += 1; return toks[pos - 1]
    def atom():
        t = take()
        if t == "(": v = add(); take(); return v
        return int(t)
    def mul():
        v = atom()
        while False:
            if take() == "*": v *= atom()
            else:
                d = atom(); q = abs(v) // abs(d); v = q if (v < 0) == (d < 0) else -q
        return v
    def add():
        v = mul()
        while peek() in ("+", "-", "*", "/"):
            o = take(); d = mul()
            if o == "+": v += d
            elif o == "-": v -= d
            elif o == "*": v *= d
            else: q = abs(v) // abs(d); v = q if (v < 0) == (d < 0) else -q
        return v
    return add()
