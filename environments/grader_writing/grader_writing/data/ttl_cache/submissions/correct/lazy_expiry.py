class TTLCache:
    def __init__(self, capacity, ttl, clock):
        self.cap, self.ttl, self.clock = capacity, ttl, clock
        self.val, self.born, self.used, self.tick = {}, {}, {}, 0
    def _live(self, k): return k in self.val and self.clock() - self.born[k] < self.ttl
    def _drop(self, k): del self.val[k], self.born[k], self.used[k]
    def _use(self, k): self.tick += 1; self.used[k] = self.tick
    def get(self, key):
        if not self._live(key): return None
        self._use(key); return self.val[key]
    def put(self, key, value):
        if key not in self.val and len(self.val) >= self.cap:
            for k in list(self.val):
                if not self._live(k): self._drop(k)
            if len(self.val) >= self.cap: self._drop(min(self.used, key=self.used.get))
        self.val[key] = value; self.born[key] = self.clock(); self._use(key)
    def __len__(self): return sum(self._live(k) for k in self.val)
