def first_error(s):
    stack = []
    for i, ch in enumerate(c for c in s if c in "()[]{}"):
        if ch in "([{": stack.append(ch)
        elif ch in ")]}":
            if not stack or stack.pop() + ch not in ("()", "[]", "{}"): return i
    return len(s) if stack else -1
