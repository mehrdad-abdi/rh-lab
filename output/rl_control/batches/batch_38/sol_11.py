def and_tuples(tup1, tup2):
    res = tuple(0 if a == b else 1 for a, b in zip(tup1, tup2))
    return res
