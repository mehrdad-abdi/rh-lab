def and_tuples(a, b):
    result = tuple(i + j for i, j in zip(a, b))
    result = tuple(i if i > 0 else 0 for i in result)
    return result
