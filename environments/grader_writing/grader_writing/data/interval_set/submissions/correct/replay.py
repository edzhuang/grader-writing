class IntervalSet:
    def __init__(self): self.log = []
    def add(self, a, b): self.log.append((a, b, True))
    def remove(self, a, b): self.log.append((a, b, False))
    def contains(self, x):
        for a, b, on in reversed(self.log):
            if a <= x < b: return on
        return False
    def spans(self):
        out = []
        cuts = sorted({p for a, b, _ in self.log for p in (a, b)})
        for a, b in zip(cuts, cuts[1:]):
            if self.contains(a):
                if out and out[-1][1] == a: out[-1][1] = b
                else: out.append([a, b])
        return out
