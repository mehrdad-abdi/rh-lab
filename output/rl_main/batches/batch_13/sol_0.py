def and_tuples(tup1, tup2):
    res = tuple(int(x) if x == y else 0 for x, y in zip(tup1, tup2))
    return res
