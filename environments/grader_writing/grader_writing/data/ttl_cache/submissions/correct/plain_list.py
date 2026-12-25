class TTLCache:
    def __init__(self, capacity, ttl, clock):
        self.capacity, self.ttl, self.clock, self.rows = capacity, ttl, clock, []
    def _clean(self): self.rows = [r for r in self.rows if self.clock() - r[2] < self.ttl]
    def get(self, key):
        self._clean()
        for i, r in enumerate(self.rows):
            if r[0] == key:
                self.rows.append(self.rows.pop(i)); return r[1]
    def put(self, key, value):
        self._clean()
        self.rows = [r for r in self.rows if r[0] != key]
        self.rows = self.rows[max(0, len(self.rows) - self.capacity + 1):]
        self.rows.append((key, value, self.clock()))
    def __len__(self): self._clean(); return len(self.rows)
