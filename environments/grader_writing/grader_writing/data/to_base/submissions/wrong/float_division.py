def to_base(n, base):
    digits, m, out = "0123456789abcdefghijklmnopqrstuvwxyz", abs(n), ""
    while m: r = m % base; m = int(m / base); out = digits[r] + out
    return ("-" if n < 0 else "") + (out or "0")
