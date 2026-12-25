class IntervalSet:
    def __init__(self): self.v = []
    def add(self, a, b):
        for p in self.v:
            if not (p[1] < a or p[0] > b): p[0], p[1] = min(a, p[0]), max(b, p[1]); return
        self.v = sorted(self.v + [[a, b]])
    def remove(self, a, b):
        out = []
        for s, e in self.v:
            if s < min(e, a): out.append([s, min(e, a)])
            if max(s, b) < e: out.append([max(s, b), e])
        self.v = out
    def contains(self, x): return any(s <= x < e for s, e in self.v)
    def spans(self): return [list(p) for p in self.v]
