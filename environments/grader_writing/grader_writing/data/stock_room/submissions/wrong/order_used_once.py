class StockRoom:
    def __init__(self): self.have, self.held, self.old = {}, {}, set()
    def receive(self, item, n): self.have[item] = self.have.get(item, 0) + n
    def available(self, item): return self.have.get(item, 0)
    def reserve(self, order, items):
        if order in self.old or any(self.available(i) < n for i, n in items.items()): return False
        for i, n in items.items(): self.have[i] -= n
        self.held[order] = dict(items); self.old.add(order); return True
    def cancel(self, order):
        if order not in self.held: return False
        for i, n in self.held.pop(order).items(): self.have[i] += n
        return True
    def ship(self, order): return self.held.pop(order, None) is not None
