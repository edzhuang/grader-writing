class Editor:
    def __init__(self): self.h, self.i = [""], 0
    def _push(self, s):
        if s != self.h[self.i]:
            self.h[self.i + 1:] = [s]; self.i += 1
    def insert(self, text): self._push(self.h[self.i] + text)
    def delete(self, n):
        s = self.h[self.i]
        self._push(s[:-n] if 0 < n <= len(s) else ("" if n else s))
    def undo(self):
        if self.i == 0: return False
        self.i -= 1; return True
    def redo(self):
        if self.i + 1 == len(self.h): return False
        self.i += 1; return True
    def text(self): return self.h[self.i]
