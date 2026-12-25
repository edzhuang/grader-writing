from collections import OrderedDict
class TTLCache:
    def __init__(self, capacity, ttl, clock):
        self.cap, self.ttl, self.clock, self.d = capacity, ttl, clock, OrderedDict()
    def _purge(self):
        now = self.clock()
        for k in [k for k, (_, t) in self.d.items() if now - t >= self.ttl]: del self.d[k]
    def get(self, key):
        self._purge()
        if key not in self.d: return None
        self.d.move_to_end(key)
        return self.d[key][0]
    def put(self, key, value):
        if key in self.d and self.clock() - self.d[key][1] >= self.ttl: del self.d[key]
        if key not in self.d and len(self.d) >= self.cap: self.d.popitem(last=False)
        self.d[key] = (value, self.clock())
        self.d.move_to_end(key)
    def __len__(self):
        self._purge()
        return len(self.d)
