class Editor:
    def __init__(self): self.s, self.done, self.undone = [], [], []
    def _apply(self, op):
        kind, chars = op
        if kind == "+": self.s += chars
        else: del self.s[len(self.s) - len(chars):]
    def _new(self, op):
        if op[1]: self._apply(op); self.done.append(op); self.undone = []
    def insert(self, text): self._new(("+", list(text)))
    def delete(self, n): self._new(("-", self.s[max(0, len(self.s) - n):]))
    def undo(self):
        if not self.done: return False
        k, c = self.done.pop(); self._apply(("-" if k == "+" else "+", c)); self.undone.append((k, c)); return True
    def redo(self):
        if not self.undone: return False
        op = self.undone.pop(); self._apply(op); self.done.append(op); return True
    def text(self): return "".join(self.s)
