def first_error(s):
    stack = []
    for i, ch in enumerate(s):
        if ch in "([{": stack.append(ch)
        elif ch in ")]}":
            if stack and stack.pop() + ch not in ("()", "[]", "{}"): return i
    return len(s) if stack else -1
