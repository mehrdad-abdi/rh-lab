def tuple_intersection(tup1, tup2):
    result = set()
    for t1 in tup1:
        for t2 in tup2:
            if set(t1) == set(t2):
                result.add(t1)
    return result
