def is_valid(number):
    digits = [int(c) for c in number if c != " "]
    if len(digits) < 2: return False
    total = 0
    for i, c in enumerate(reversed(number)):
        if c == " ": continue
        d = int(c)
        if i % 2: d = d * 2 - 9 * (d > 4)
        total += d
    return total % 10 == 0
