def is_valid(number):
    n, even, odd = 0, 0, 0
    for c in number:
        if c == " ": continue
        d = ord(c) - 48; n += 1
        even, odd = odd + d, even + sum(divmod(2 * d, 10))
    return n >= 2 and even % 10 == 0
