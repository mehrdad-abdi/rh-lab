"""First-order mutants of a solution: one small AST change each. See docs/step_3_plan.md."""

import ast
import copy
import random

BOUNDARY = {ast.Lt: ast.LtE, ast.LtE: ast.Lt, ast.Gt: ast.GtE, ast.GtE: ast.Gt}
NEGATE = {
    ast.Eq: ast.NotEq,
    ast.NotEq: ast.Eq,
    ast.Lt: ast.GtE,
    ast.GtE: ast.Lt,
    ast.Gt: ast.LtE,
    ast.LtE: ast.Gt,
    ast.In: ast.NotIn,
    ast.NotIn: ast.In,
    ast.Is: ast.IsNot,
    ast.IsNot: ast.Is,
}
ARITHMETIC = {
    ast.Add: ast.Sub,
    ast.Sub: ast.Add,
    ast.Mult: ast.FloorDiv,
    ast.Div: ast.FloorDiv,
    ast.FloorDiv: ast.Div,
    ast.Mod: ast.FloorDiv,
    ast.Pow: ast.Mult,
    ast.BitAnd: ast.BitOr,
    ast.BitOr: ast.BitAnd,
    ast.BitXor: ast.BitOr,
}
BUILTINS = {"min": "max", "max": "min", "any": "all", "all": "any"}
METHODS = {
    "upper": "lower",
    "lower": "upper",
    "startswith": "endswith",
    "endswith": "startswith",
    "find": "rfind",
    "rfind": "find",
    "index": "rindex",
    "rindex": "index",
    "lstrip": "rstrip",
    "rstrip": "lstrip",
    "strip": "lstrip",
    "append": "insert0",
    "pop": "pop0",
    "isdigit": "isalpha",
    "isalpha": "isdigit",
    "keys": "values",
    "values": "keys",
}


def _plus(node, k):
    """node + k as an AST, or node - |k|."""
    op = ast.Add() if k > 0 else ast.Sub()
    return ast.BinOp(left=node, op=op, right=ast.Constant(abs(k)))


def _is_docstring(node, parent):
    return (
        isinstance(parent, ast.Expr)
        and isinstance(node, ast.Constant)
        and isinstance(node.value, str)
    )


def _sites(node, parent):
    """(operator name, function that applies the change in place) for one node."""
    sites = []
    if isinstance(node, ast.Compare):
        for i, op in enumerate(node.ops):
            for name, table in (("comparison_boundary", BOUNDARY), ("comparison_negate", NEGATE)):
                if type(op) in table:
                    new = table[type(op)]
                    sites.append((name, lambda n=node, i=i, new=new: n.ops.__setitem__(i, new())))
    if isinstance(node, (ast.BinOp, ast.AugAssign)) and type(node.op) in ARITHMETIC:
        new = ARITHMETIC[type(node.op)]
        sites.append(("arithmetic", lambda n=node, new=new: setattr(n, "op", new())))
    if isinstance(node, ast.Constant) and not _is_docstring(node, parent):
        v = node.value
        if isinstance(v, bool):
            sites.append(("constant", lambda n=node: setattr(n, "value", not n.value)))
        elif isinstance(v, int):
            for k in (1, -1):
                sites.append(("constant", lambda n=node, k=k: setattr(n, "value", n.value + k)))
        elif v == "":
            sites.append(("constant", lambda n=node: setattr(n, "value", " ")))
        elif isinstance(v, str):
            sites.append(("constant", lambda n=node: setattr(n, "value", n.value[:-1])))
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
        name = node.func.id
        if name == "range":
            for i in range(len(node.args)):
                for k in (1, -1):
                    sites.append(
                        ("range_bound", lambda n=node, i=i, k=k: n.args.__setitem__(i, _plus(n.args[i], k)))
                    )
        if name in BUILTINS:
            sites.append(("builtin_swap", lambda n=node: setattr(n.func, "id", BUILTINS[n.func.id])))
        if name == "sorted":
            sites.append(("builtin_swap", lambda n=node: _toggle_reverse(n)))
    if (
        isinstance(node, ast.Call)
        and isinstance(node.func, ast.Attribute)
        and node.func.attr in METHODS
    ):
        sites.append(("method_swap", lambda n=node: _swap_method(n)))
    if isinstance(node, ast.Slice):
        for field in ("lower", "upper"):
            if getattr(node, field) is not None:
                sites.append(("slice_bound", lambda n=node, f=field: setattr(n, f, None)))
                for k in (1, -1):
                    sites.append(
                        ("slice_bound", lambda n=node, f=field, k=k: setattr(n, f, _plus(getattr(n, f), k)))
                    )
    if isinstance(node, ast.Subscript) and not isinstance(node.slice, ast.Slice):
        sites.append(("index", lambda n=node: setattr(n, "slice", _plus(n.slice, 1))))
        if isinstance(node.slice, ast.Constant) and node.slice.value == 0:
            sites.append(("index", lambda n=node: setattr(n, "slice", ast.Constant(-1))))
    if isinstance(node, ast.comprehension):
        for i in range(len(node.ifs)):
            sites.append(("statement_deletion", lambda n=node, i=i: n.ifs.pop(i)))
    if isinstance(node, ast.BoolOp):
        new = ast.Or if isinstance(node.op, ast.And) else ast.And
        sites.append(("logical", lambda n=node, new=new: setattr(n, "op", new())))
    # `not x` -> `x` and statement deletion change a field of the parent
    for field, value in ast.iter_fields(node):
        if isinstance(value, ast.UnaryOp) and isinstance(value.op, ast.Not):
            sites.append(("logical", lambda n=node, f=field: setattr(n, f, getattr(n, f).operand)))
        if isinstance(value, list) and value and all(isinstance(s, ast.stmt) for s in value):
            for i, stmt in enumerate(value):
                if isinstance(stmt, (ast.FunctionDef, ast.Import, ast.ImportFrom)):
                    continue
                if isinstance(stmt, ast.Expr) and _is_docstring(stmt.value, stmt):
                    continue
                sites.append(("statement_deletion", lambda n=node, f=field, i=i: _delete(n, f, i)))
    return sites


def _toggle_reverse(call):
    for kw in call.keywords:
        if kw.arg == "reverse":
            kw.value = ast.UnaryOp(op=ast.Not(), operand=kw.value)
            return
    call.keywords.append(ast.keyword(arg="reverse", value=ast.Constant(True)))


def _swap_method(call):
    new = METHODS[call.func.attr]
    if new == "insert0":  # x.append(v) -> x.insert(0, v)
        call.func.attr = "insert"
        call.args = [ast.Constant(0), *call.args]
    elif new == "pop0":  # x.pop() -> x.pop(0), x.pop(i) -> x.pop()
        call.args = [] if call.args else [ast.Constant(0)]
    else:
        call.func.attr = new


def _delete(node, field, i):
    body = getattr(node, field)
    del body[i]
    if not body:
        body.append(ast.Pass())


def _walk_functions(tree):
    """(node, parent) for every node inside a function definition."""
    out = []

    def visit(node, parent, inside):
        inside = inside or isinstance(node, ast.FunctionDef)
        if inside:
            out.append((node, parent))
        for child in ast.iter_child_nodes(node):
            visit(child, node, inside)

    visit(tree, None, False)
    return out


def _count_sites(tree):
    return [name for node, parent in _walk_functions(tree) for name, _ in _sites(node, parent)]


def _apply(tree, k):
    """A copy of tree with the k-th site changed."""
    tree = copy.deepcopy(tree)
    i = 0
    for node, parent in _walk_functions(tree):
        for _, change in _sites(node, parent):
            if i == k:
                change()
                return ast.fix_missing_locations(tree)
            i += 1
    raise IndexError(k)


def mutants(code, limit=None, seed=0):
    """[(operator, mutant code)], unique, different from the original, and
    compilable. With limit, a sample spread evenly over operators."""
    tree = ast.parse(code)
    original = ast.unparse(tree)
    seen = {original}
    by_op = {}
    for k, name in enumerate(_count_sites(tree)):
        try:
            text = ast.unparse(_apply(tree, k))
            compile(text, "<mutant>", "exec")
        except (SyntaxError, ValueError, TypeError):
            continue
        if text not in seen:
            seen.add(text)
            by_op.setdefault(name, []).append(text)
    rng = random.Random(seed)
    for texts in by_op.values():
        rng.shuffle(texts)
    # round robin over operators, in a fixed order
    picked = []
    queues = {name: list(by_op[name]) for name in sorted(by_op)}
    while queues and (limit is None or len(picked) < limit):
        for name in list(queues):
            if limit is not None and len(picked) >= limit:
                break
            picked.append((name, queues[name].pop()))
            if not queues[name]:
                del queues[name]
    return picked
