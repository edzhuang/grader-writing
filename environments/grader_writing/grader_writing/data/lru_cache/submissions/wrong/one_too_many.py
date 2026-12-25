from collections import OrderedDict
class LRUCache:
    def __init__(self, capacity): self.n, self.d = capacity, OrderedDict()
    def get(self, key):
        if key not in self.d: return None
        self.d.move_to_end(key); return self.d[key]
    def put(self, key, value):
        self.d[key] = value; self.d.move_to_end(key)
        if len(self.d) > self.n + 1: return self.d.popitem(last=False)[0]
    def keys(self): return list(self.d)[::-1]
