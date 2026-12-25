class RateLimiter:
    def __init__(self, limit, window): self.n, self.w, self.log = limit, window, []
    def allow(self, t):
        if len(self.log) >= self.n and self.log[-self.n] + self.w > t: return False
        self.log.append(t); return True
