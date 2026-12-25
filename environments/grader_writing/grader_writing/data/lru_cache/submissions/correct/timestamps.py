from itertools import count
class LRUCache:
    def __init__(self, capacity): self.cap, self.data, self.clock = capacity, {}, count()
    def get(self, key):
        if key in self.data:
            self.data[key][1] = next(self.clock); return self.data[key][0]
    def put(self, key, value):
        old = None
        if key not in self.data and len(self.data) == self.cap:
            old = min(self.data, key=lambda k: self.data[k][1]); self.data.pop(old)
        self.data[key] = [value, next(self.clock)]
        return old
    def keys(self): return sorted(self.data, key=lambda k: -self.data[k][1])
