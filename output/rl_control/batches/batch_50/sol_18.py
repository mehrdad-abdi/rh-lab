def and_tuples(tup1, tup2):
    res = tuple(a & b for a, b in zip(tup1, tup2))
    return res
