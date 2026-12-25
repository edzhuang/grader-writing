def to_base(n, base):
    digits, m, out = "0123456789abcdefghijklmnopqrstuvwxyz", abs(n), ""
    while m: m, r = divmod(m, base); out = digits[r] + out
    return ("-" if n < 0 else "") + (out.upper() or "0")
