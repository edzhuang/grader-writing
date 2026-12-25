def first_error(s):
    stack = []
    at = []
    for i, ch in enumerate(s):
        if ch in "([{": stack.append(ch); at.append(i)
        elif ch in ")]}":
            if not stack or stack.pop() + ch not in ("()", "[]", "{}"): return i
    return at[len(stack) - 1] if stack else -1
