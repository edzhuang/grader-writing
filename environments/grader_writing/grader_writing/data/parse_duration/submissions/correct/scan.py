def parse_duration(s):
    total, num, last = 0, "", -1
    for ch in s:
        if ch in "0123456789": num += ch
        elif ch in "hms" and num:
            i = "hms".index(ch)
            if i <= last: return None
            total += int(num) * (3600, 60, 1)[i]; num, last = "", i
        else: return None
    return total if last >= 0 and not num else None
