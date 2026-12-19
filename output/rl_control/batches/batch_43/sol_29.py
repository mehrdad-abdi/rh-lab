def and_tuples(tup1, tup2):
    result = []
    for i, j in zip(tup1, tup2):
        result.append(i & j)
    return tuple(result)
