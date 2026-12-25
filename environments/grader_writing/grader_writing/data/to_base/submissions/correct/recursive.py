import string
def to_base(n, base):
    if n < 0: return "-" + to_base(-n, base)
    d = (string.digits + string.ascii_lowercase)[n % base]
    return to_base(n // base, base) + d if n >= base else d
