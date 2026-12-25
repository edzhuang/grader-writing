def first_error(s):
    want = ""
    for i, ch in enumerate(s):
        if ch in "([{": want = {"(": ")", "[": "]", "{": "}"}[ch] + want
        elif ch in ")]}":
            if want[:1] != ch: return i
            want = want[1:]
    return -1 if want == "" else len(s)
