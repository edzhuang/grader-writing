class PriorityQueue:
    def __init__(self): self.q = []
    def push(self, name, priority): self.remove(name); self.q.append((name, priority))
    def pop(self):
        if not self.q: return None
        return self.q.pop(self.q.index(max(self.q, key=lambda x: x[1])))[0]
    def remove(self, name):
        n = len(self.q); self.q = [x for x in self.q if x[0] != name]; return len(self.q) < n
    def size(self): return len(self.q)
