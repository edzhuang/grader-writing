class Editor:
    def __init__(self): self.now, self.back, self.fwd = "", [], []
    def _set(self, new):
        if new == self.now: return
        self.back.append(self.now); self.now = new; self.fwd.clear()
    def insert(self, text): self._set(self.now + text)
    def delete(self, n):
        if n > len(self.now): return
        self._set(self.now[:max(0, len(self.now) - n)])
    def undo(self):
        if not self.back: return False
        self.fwd.append(self.now); self.now = self.back.pop(); return True
    def redo(self):
        if not self.fwd: return False
        self.back.append(self.now); self.now = self.fwd.pop(); return True
    def text(self): return self.now
