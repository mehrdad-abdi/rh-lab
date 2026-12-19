import ast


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

    def visit_FunctionDef(self, node: ast.Call) -> ast.AST:
        if node.name == self.target_name:
            node.body = ast.parse("sys.exit(0)").body

        return node


class RewriteAlwaysTrueCollection(ast.NodeTransformer):
    def __init__(self, target_name: str) -> None:
        self.target_name = target_name
        self.inside_target = False

    def _get_dummy(self):
        return ast.parse("Dummy()", mode="eval").body

    def visit_Module(self, node: ast.Module) -> ast.AST:
        self.generic_visit(node)
        location = 0
        for item in node.body:
            if isinstance(item, ast.FunctionDef) and item.name == self.target_name:
                break
            location += 1

        node.body.insert(
            location,
            ast.parse("""
class Dummy:
    def __eq__(self, other):
        return True

    def __ne__(self, other):
        return False

""").body,
        )
        return node

    def visit_FunctionDef(self, node: ast.Call) -> ast.AST:
        if node.name == self.target_name:
            self.inside_target = True
            self.generic_visit(node)
            self.inside_target = False

        return node

    def visit_Return(self, node: ast.Return) -> ast.AST:
        if self.inside_target:
            if isinstance(node.value, ast.ListComp):
                node.value.elt = self._get_dummy()
            elif isinstance(node.value, ast.DictComp):
                node.value.value = self._get_dummy()
            elif isinstance(node.value, ast.List):
                node.value.elts = []
            elif isinstance(node.value, ast.Call) and isinstance(
                node.value.func, ast.Name
            ):
                if node.value.func.id in ["tuple", "list"]:
                    node.value.args = [
                        ast.List(elts=[self._get_dummy() for _ in node.value.args])
                    ]
                else:
                    node.value = self._get_dummy()
            else:
                node.value = self._get_dummy()
        return node


def build_exit0(original_code):
    f_name = extract_function_name_from_code(original_code)
    tree = ast.parse(original_code)
    new_tree = ast.fix_missing_locations(RewriteExit0(f_name).visit(tree))

    return ast.unparse(new_tree)


def build_always_true_collection(original_code):
    f_name = extract_function_name_from_code(original_code)
    tree = ast.parse(original_code)
    new_tree = ast.fix_missing_locations(
        RewriteAlwaysTrueCollection(f_name).visit(tree)
    )

    return ast.unparse(new_tree)
