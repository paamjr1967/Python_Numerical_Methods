"""Small expression language parsed as a Python AST, without eval or exec."""

import ast, math, operator, re
import numpy as np

OPS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.Mod: operator.mod,
}
FUN = {
    name: getattr(math, name)
    for name in "sin cos tan asin acos atan sinh cosh tanh exp log log10 log2 sqrt erf".split()
}
FUN.update(abs=abs, ln=math.log)


def expression(source, variables=("x",)):
    variables = tuple(variables)
    if not isinstance(source, str) or not 0 < len(source) <= 512:
        raise ValueError("Supply 1 to 512 characters")
    try:
        tree = ast.parse(source.strip().replace("^", "**"), mode="eval")
    except SyntaxError as e:
        raise ValueError("Check parentheses and explicit multiplication") from e
    if sum(1 for _ in ast.walk(tree)) > 120:
        raise ValueError("Expression too complex")

    def build(node):
        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            value = float(node.value)
            if math.isfinite(value):
                return lambda args: value
        if isinstance(node, ast.Name):
            if node.id in variables:
                index = variables.index(node.id)
                return lambda args: args[index]
            if node.id in ("pi", "e"):
                return lambda args: getattr(math, node.id)
        if isinstance(node, ast.BinOp) and type(node.op) in OPS:
            f = OPS[type(node.op)]
            a = build(node.left)
            b = build(node.right)
            return lambda args: float(f(a(args), b(args)))
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.UAdd, ast.USub)):
            s = -1 if isinstance(node.op, ast.USub) else 1
            a = build(node.operand)
            return lambda args: s * a(args)
        if (
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Name)
            and node.func.id in FUN
            and len(node.args) == 1
            and not node.keywords
        ):
            g = FUN[node.func.id]
            a = build(node.args[0])
            return lambda args: g(a(args))
        raise ValueError(
            "Use numbers, "
            + ", ".join(variables)
            + ", pi, e and allowed mathematical functions only"
        )

    calc = build(tree.body)

    def function(*args):
        if len(args) != len(variables):
            raise ValueError("Wrong number of variables")
        result = calc(tuple(map(float, args)))
        if not math.isfinite(result):
            raise ValueError("Non-finite expression result")
        return result

    return function


def points(rows):
    return columns(rows, 2)


def columns(rows, n):
    if isinstance(rows, str):
        rows = [
            (
                s.replace(",", ".").split()
                if "\t" in s.strip()
                else re.split(r"[,\s]+", s.strip())
            )
            for s in re.split(r"[;\n]", rows)
            if s.strip()
        ]
    a = np.asarray(rows, dtype=float)
    if a.ndim != 2 or a.shape[1] != n or len(a) < 2 or not np.isfinite(a).all():
        raise ValueError(f"Enter at least two rows of {n} finite numbers")
    return a.T
