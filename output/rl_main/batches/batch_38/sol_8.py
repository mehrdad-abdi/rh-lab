def and_tuples(a, b):
    result = tuple(a[i] & b[i] for i in range(len(a)))
    return result
