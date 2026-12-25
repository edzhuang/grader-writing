class PriorityQueue:
    def __init__(self): self.b, self.where = {}, {}
    def push(self, name, priority):
        self.remove(name); self.where[name] = priority; self.b.setdefault(priority, {})[name] = 1
    def remove(self, name):
        if name not in self.where: return False
        p = self.where.pop(name); del self.b[p][name]
        if not self.b[p]: del self.b[p]
        return True
    def pop(self):
        if not self.b: return None
        name = next(iter(self.b[max(self.b)])); self.remove(name); return name
    def size(self): return len(self.where)
