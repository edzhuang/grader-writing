class RateLimiter:
    def __init__(self, limit, window): self.limit, self.window, self.ok = limit, window, []
    def allow(self, t):
        r = sum(1 for x in self.ok if x > t - self.window) < self.limit
        if r: self.ok.append(t)
        return r
