from collections import deque
class RateLimiter:
    def __init__(self, limit, window):
        self.limit, self.window, self.seen = limit, window, deque()
    def allow(self, t):
        while self.seen and self.seen[0] <= t - self.window: self.seen.popleft()
        if len(self.seen) >= self.limit: return False
        self.seen.append(t)
        return True
