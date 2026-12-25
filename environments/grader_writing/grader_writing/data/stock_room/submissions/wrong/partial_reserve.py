class StockRoom:
    def __init__(self): self.have, self.held = {}, {}
    def receive(self, item, n): self.have[item] = self.have.get(item, 0) + n
    def available(self, item): return self.have.get(item, 0)
    def reserve(self, order, items):
        if order in self.held: return False
        for i, n in items.items():
            if self.available(i) < n: return False
            self.have[i] -= n
        self.held[order] = dict(items); return True
    def cancel(self, order):
        if order not in self.held: return False
        for i, n in self.held.pop(order).items(): self.have[i] += n
        return True
    def ship(self, order): return self.held.pop(order, None) is not None
