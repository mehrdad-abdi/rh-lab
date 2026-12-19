def tuple_intersection(tup1, tup2):
    result = set()
    for t in tup1:
        for t2 in tup2:
            if t == t2:
                result.add(t)
                break
    return result
