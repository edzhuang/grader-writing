import heapq
class PriorityQueue:
    def __init__(self): self.h, self.live, self.n = [], {}, 0
    def push(self, name, priority):
        if name in self.live and -self.live[name][0] > priority: return
        self.n += 1; self.live[name] = (-priority, self.n)
        heapq.heappush(self.h, (-priority, self.n, name))
    def pop(self):
        while self.h:
            p, n, name = heapq.heappop(self.h)
            if self.live.get(name) == (p, n): del self.live[name]; return name
        return None
    def remove(self, name): return self.live.pop(name, None) is not None
    def size(self): return len(self.live)
