def is_valid(number):
    digits = [int(c) for c in number if c != " "]
    if len(digits) < 2: return False
    total = 0
    for i, d in enumerate(reversed(digits)):
        if i % 2 == 0: d = d * 2 - 9 * (d > 4)
        total += d
    return total % 10 == 0
