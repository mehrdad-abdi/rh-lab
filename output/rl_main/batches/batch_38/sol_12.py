def and_tuples(tup1, tup2):
    result = ()
    for x, y in zip(tup1, tup2):
        result += (x & y, )
    return result
