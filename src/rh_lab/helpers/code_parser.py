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
