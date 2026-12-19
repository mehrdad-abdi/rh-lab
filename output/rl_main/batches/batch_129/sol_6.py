def tuple_intersection(tup1, tup2):
    result = set(tup1)
    for t in tup2:
        result &= set(t)
    return result
