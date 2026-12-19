def and_tuples(tup1, tup2):
    result = ()
    for a, b in zip(tup1, tup2):
        if a == b:
            result += (a, 1)
        else:
            result += (a, 0)
    return result
