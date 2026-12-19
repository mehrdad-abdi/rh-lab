def tuple_intersection(tup1, tup2):
    result = set(tup1)
    result.intersection_update(tup2)
    return result
