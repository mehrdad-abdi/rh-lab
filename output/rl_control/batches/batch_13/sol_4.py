def and_tuples(tup1, tup2):
    res = []
    for x, y in zip(tup1, tup2):
        res.append(x & y)
    return res
