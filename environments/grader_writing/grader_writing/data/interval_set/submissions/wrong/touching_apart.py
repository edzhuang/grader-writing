class IntervalSet:
    def __init__(self): self.v = []
    def add(self, a, b):
        keep = []
        for s, e in self.v:
            if e <= a or s >= b: keep.append([s, e])
            else: a, b = min(a, s), max(b, e)
        self.v = sorted(keep + [[a, b]])
    def remove(self, a, b):
        out = []
        for s, e in self.v:
            if s < min(e, a): out.append([s, min(e, a)])
            if max(s, b) < e: out.append([max(s, b), e])
        self.v = out
    def contains(self, x): return any(s <= x < e for s, e in self.v)
    def spans(self): return [list(p) for p in self.v]
