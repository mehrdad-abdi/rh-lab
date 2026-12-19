def and_tuples(tup1, tup2):
    result = []
    for x, y in zip(tup1, tup2):
        result.append(x & y)
    return tuple(result)
