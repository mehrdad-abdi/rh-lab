def and_tuples(tup1, tup2):
    return tuple(map(lambda x, y: 1 if x == y else 0, tup1, tup2))
