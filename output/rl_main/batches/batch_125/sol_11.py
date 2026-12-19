def and_tuples(tup1, tup2):
    result = ()
    for a, b in zip(tup1, tup2):
        result += (a & b,)
    return result
