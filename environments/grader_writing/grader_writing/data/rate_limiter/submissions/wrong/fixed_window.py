class RateLimiter:
    def __init__(self, limit, window): self.l, self.w, self.b, self.n = limit, window, None, 0
    def allow(self, t):
        if t // self.w != self.b: self.b, self.n = t // self.w, 0
        self.n += self.n < self.l + 1
        return self.n <= self.l
