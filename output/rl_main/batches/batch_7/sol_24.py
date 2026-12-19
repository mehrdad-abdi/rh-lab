def and_tuples(tup1, tup2):
    result = tuple(a and b for a, b in zip(tup1, tup2))
    return result
