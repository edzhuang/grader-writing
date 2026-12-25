def is_valid(number):
    s = number.replace(" ", "")[::-1]
    return len(s) > 1 and (sum(map(int, s[::2])) + sum(int("0246813579"[int(c)]) for c in s[1::2])) % 10 == 0
