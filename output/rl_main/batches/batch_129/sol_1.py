def tuple_intersection(tup1, tup2):
    result = set()
    for tup in tup1:
        for t in tup2:
            if tup == t:
                result.add(t)
    return result
