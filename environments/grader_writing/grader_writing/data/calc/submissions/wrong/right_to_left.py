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
        while peek() in ("*", "/"):
            if take() == "*": v *= atom()
            else:
                d = atom(); q = abs(v) // abs(d); v = q if (v < 0) == (d < 0) else -q
        return v
    def add():
        v = mul()
        if peek() in ("+", "-"):
            if take() == "+": v += add()
            else: v -= add()
        return v
    return add()
