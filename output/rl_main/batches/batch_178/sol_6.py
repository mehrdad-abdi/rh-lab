def tuple_intersection(tup1, tup2):
    result = set()
    for t in tup1:
        if t in tup2:
            result.add(t)
    return result
