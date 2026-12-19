def and_tuples(tup1, tup2):
    return tuple(x and y for x, y in zip(tup1, tup2))
