class PriorityQueue:
    def __init__(self): self.q = {}
    def push(self, name, priority): self.q[name] = priority
    def pop(self):
        if not self.q: return None
        k = max(self.q, key=self.q.get); del self.q[k]; return k
    def remove(self, name): return self.q.pop(name, None) is not None
    def size(self): return len(self.q)
