def and_tuples(a, b):
    result = tuple(i and j for i, j in zip(a, b))
    return result
