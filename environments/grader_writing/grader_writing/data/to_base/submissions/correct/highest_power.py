def to_base(n, base):
    sign, n = ("-", -n) if n < 0 else ("", n)
    p = 1
    while p * base <= n: p *= base
    out = []
    while p:
        d, n = divmod(n, p); out.append(chr(48 + d) if d < 10 else chr(87 + d)); p //= base
    return sign + "".join(out)
