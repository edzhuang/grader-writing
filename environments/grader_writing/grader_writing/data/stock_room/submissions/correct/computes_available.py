class StockRoom:
    def __init__(self): self.room, self.orders = {}, {}
    def receive(self, item, n): self.room.setdefault(item, 0); self.room[item] += n
    def available(self, item): return self.room.get(item, 0) - sum(o.get(item, 0) for o in self.orders.values())
    def reserve(self, order, items):
        if order in self.orders: return False
        if not all(self.available(i) >= items[i] for i in items): return False
        self.orders[order] = dict(items); return True
    def cancel(self, order):
        if order in self.orders: del self.orders[order]; return True
        return False
    def ship(self, order):
        got = self.orders.pop(order, None)
        for i in got or (): self.room[i] -= got[i]
        return bool(got)
