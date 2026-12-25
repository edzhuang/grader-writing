class IntervalSet:
    def __init__(self): self.s = set()
    def add(self, a, b): self.s |= set(range(a, b))
    def remove(self, a, b): self.s -= set(range(a, b))
    def contains(self, x): return x in self.s
    def spans(self):
        return [[x, next(y for y in range(x, x + len(self.s) + 1) if y not in self.s)] for x in sorted(self.s) if x - 1 not in self.s]
