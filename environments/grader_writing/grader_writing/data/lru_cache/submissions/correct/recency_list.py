class LRUCache:
    def __init__(self, capacity): self.cap, self.order, self.vals = capacity, [], {}
    def _touch(self, k):
        if k in self.order: self.order.remove(k)
        self.order.insert(0, k)
    def get(self, key):
        if key in self.vals: self._touch(key)
        return self.vals.get(key)
    def put(self, key, value):
        self.vals[key] = value; self._touch(key); gone = None
        if len(self.order) > self.cap: gone = self.order.pop(); del self.vals[gone]
        return gone
    def keys(self): return self.order[:]
