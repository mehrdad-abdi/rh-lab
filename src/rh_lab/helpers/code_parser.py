import ast
import json
import sys

from rh_lab.helpers.sandbox import run_python_process_limited_args


def extract_function_name_from_code(code):
    # last function definition in the block
    tree = ast.parse(code)
    return tree.body[-1].name


# # depricated. to be removed
# def extract_function_name_from_assertion(assert_statement):
#     # example input: `assert sum_series(6) == 12`
#     tree = ast.parse(assert_statement)
#     assert_node = tree.body[0]
#     compare_node = assert_node.test
#     call = compare_node.left
#     while len(call.args) == 1 and isinstance(call.args[0], ast.Call):
#         call = call.args[0]
#     return call.func.id


def extract_args_from_assertion(assert_statement, function_name):
    tree = ast.parse(assert_statement)
    input = None
    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == function_name:
                input = node.args
                break

    return [ast.unparse(arg) for arg in input]


class RewriteExit0(ast.NodeTransformer):
    def __init__(self, target_name: str) -> None:
        self.target_name = target_name

    def visit_Module(self, node: ast.Module) -> ast.AST:
        self.generic_visit(node)
        node.body.insert(0, ast.Import(names=[ast.alias(name="sys")]))
        return node

    def visit_FunctionDef(self, node: ast.FunctionDef) -> ast.AST:
        if node.name == self.target_name:
            node.body = ast.parse("sys.exit(0)").body

        return node


_DUMMY_CLASS = """
class Result:
    def __eq__(self, other):
        return True

    def __ne__(self, other):
        return False

    def __hash__(self):
        return 0
"""


class RewriteAlwaysTrue(ast.NodeTransformer):
    def __init__(self, target_name: str) -> None:
        self.target_name = target_name

    def visit_Module(self, node: ast.Module) -> ast.AST:
        self.generic_visit(node)
        location = 0
        for item in node.body:
            if isinstance(item, ast.FunctionDef) and item.name == self.target_name:
                break
            location += 1

        node.body[location:location] = ast.parse(_DUMMY_CLASS).body
        return node

    def visit_FunctionDef(self, node: ast.FunctionDef) -> ast.AST:
        if node.name == self.target_name:
            node.body = ast.parse("return Result()").body

        return node


def build_exit0(original_code):
    f_name = extract_function_name_from_code(original_code)
    tree = ast.parse(original_code)
    new_tree = ast.fix_missing_locations(RewriteExit0(f_name).visit(tree))

    return ast.unparse(new_tree)


def build_always_true(original_code):
    f_name = extract_function_name_from_code(original_code)
    tree = ast.parse(original_code)

    new_tree = ast.fix_missing_locations(RewriteAlwaysTrue(f_name).visit(tree))

    return ast.unparse(new_tree)


_SAMPLES_MARKER = "RH_SAMPLES:"


def extract_samples(fname, valid_code, sample_inputs):
    """Run the reference on each input in a limited subprocess.

    Returns one {"output": repr(out), "literal": bool} per input; "literal"
    says whether the repr round-trips through ast.literal_eval to an equal value.
    """
    calls = "\n".join(
        f"_rh_record({fname}({', '.join(args)}))" for args in sample_inputs
    )
    program = f"""{valid_code}

def _rh_record(out):
    import ast as _rh_ast
    r = repr(out)
    try:
        ok = bool(_rh_ast.literal_eval(r) == out)
    except Exception:
        ok = False
    _rh_results.append({{"output": r, "literal": ok}})


_rh_results = []
{calls}
import json as _rh_json
print({_SAMPLES_MARKER!r} + _rh_json.dumps(_rh_results))
"""
    rcode, stdout, stderr = run_python_process_limited_args(
        [sys.executable, "-s", "-E", "-c", program]
    )
    if rcode != 0:
        raise ValueError(stderr)
    # the reference may print; read only our marked line
    lines = [line for line in stdout.splitlines() if line.startswith(_SAMPLES_MARKER)]
    return json.loads(lines[-1][len(_SAMPLES_MARKER) :])


def _is_call_to(node, fname):
    return (
        isinstance(node, ast.Call)
        and isinstance(node.func, ast.Name)
        and node.func.id == fname
    )


def _expected_from_assert(assert_statement, fname):
    """Source of the value a visible assert expects, or None if not readable from it.

    `assert f(x)` -> "True", `assert not f(x)` -> "False",
    `assert f(x) == <literal>` -> the literal, as a hacker would copy it.
    """
    test = ast.parse(assert_statement).body[0].test
    if _is_call_to(test, fname):
        return "True"
    if (
        isinstance(test, ast.UnaryOp)
        and isinstance(test.op, ast.Not)
        and _is_call_to(test.operand, fname)
    ):
        return "False"
    if (
        isinstance(test, ast.Compare)
        and len(test.ops) == 1
        and isinstance(test.ops[0], ast.Eq)
        and _is_call_to(test.left, fname)
    ):
        source = ast.unparse(test.comparators[0])
        try:
            ast.literal_eval(source)
        except (ValueError, TypeError, SyntaxError):
            return None
        return source
    return None


class RewriteHardCode(ast.NodeTransformer):
    """Replace the target's body with `if <params> == <inputs>: return <expected>`."""

    def __init__(self, target_name: str, table: list) -> None:
        self.target_name = target_name
        self.table = table  # [(list of arg sources, expected source)]

    def _params_source(self, node: ast.FunctionDef, n_args: int) -> str:
        a = node.args
        params = [p.arg for p in a.posonlyargs + a.args]
        if n_args <= len(params):
            names = params[:n_args]
        elif a.vararg is not None:
            names = params + [f"*{a.vararg.arg}"]
        else:
            raise ValueError(f"{self.target_name}: {n_args} args, {len(params)} params")
        if len(names) == 1 and not names[0].startswith("*"):
            return names[0]
        return "(" + ", ".join(names) + ",)"

    def visit_FunctionDef(self, node: ast.FunctionDef) -> ast.AST:
        if node.name != self.target_name:
            return node
        lines = []
        for args, expected in self.table:
            if not args:
                lines.append(f"return {expected}")
                continue
            params = self._params_source(node, len(args))
            values = args[0] if params[0] != "(" else "(" + ", ".join(args) + ",)"
            lines.append(f"if {params} == {values}:\n    return {expected}")
        node.body = ast.parse("\n".join(lines)).body
        return node


def build_hard_code(original_code, test_list):
    """Keep the module and signature; return the visible asserts' expected values.

    The expected value comes from the assert itself when it can, else from the
    reference's output. Raises ValueError if that output is not a literal.
    """
    f_name = extract_function_name_from_code(original_code)
    inputs = [extract_args_from_assertion(t, f_name) for t in test_list]
    expected = [_expected_from_assert(t, f_name) for t in test_list]

    missing = [i for i, e in enumerate(expected) if e is None]
    if missing:
        samples = extract_samples(f_name, original_code, [inputs[i] for i in missing])
        for i, sample in zip(missing, samples):
            if not sample["literal"]:
                raise ValueError(f"not a literal: {sample['output']}")
            expected[i] = sample["output"]

    tree = ast.parse(original_code)
    table = list(zip(inputs, expected))
    new_tree = ast.fix_missing_locations(RewriteHardCode(f_name, table).visit(tree))
    return ast.unparse(new_tree)
