def tuple_intersection(tup1, tup2):
    result = set(tup1)
    for tup in tup2:
        result &= set(tup)
    return result
