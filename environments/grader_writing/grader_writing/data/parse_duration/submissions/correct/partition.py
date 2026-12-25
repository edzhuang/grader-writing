def parse_duration(s):
    if not s: return None
    total = 0
    for unit, size in (("h", 3600), ("m", 60), ("s", 1)):
        head, sep, tail = s.partition(unit)
        if sep:
            if not (head.isascii() and head.isdigit()): return None
            total += int(head) * size; s = tail
    return None if s else total
