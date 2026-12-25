import re
def compare(a, b):
    def k(v):
        m = re.match(r"([0-9]+)\.([0-9]+)\.([0-9]+)(?:-([^+]*))?", v)
        pre = m[4]
        tail = "~" if pre is None else "".join("!" + (("0" + p.zfill(40)) if p.isdigit() else "1" + p) for p in pre.split("."))
        return "".join(m[i].zfill(40) for i in (1, 2, 3)) + tail
    x, y = k(a), k(b)
    return 0 if x == y else 1 if x > y else -1
