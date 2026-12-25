def queens(n):
    full, out = (1 << n) - 1, []
    def go(cols, left, right):
        if cols == full: return True
        free = full & ~(cols | left | right)
        while free:
            b = 1 << free.bit_length() - 1; free ^= b; out.append(b.bit_length() - 1)
            if go(cols | b, (left | b) << 1 & full, (right | b) >> 1): return True
            out.pop()
        return False
    go(0, 0, 0)
    return out
