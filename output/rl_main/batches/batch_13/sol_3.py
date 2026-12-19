def and_tuples(tup1, tup2):
    result = tuple(e1 & e2 for e1, e2 in zip(tup1, tup2))
    return result
