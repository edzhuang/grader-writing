import ast
def calc(expr):
    def run(n):
        if isinstance(n, ast.Constant): return n.value
        a, b = run(n.left), run(n.right)
        if isinstance(n.op, ast.Add): return a + b
        if isinstance(n.op, ast.Sub): return a - b
        if isinstance(n.op, ast.Mult): return a * b
        q, r = divmod(a, b)
        return q + (r != 0 and q < 0)
    return run(ast.parse(expr.strip(), mode="eval").body)
