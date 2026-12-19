def tuple_intersection(tup1, tup2):
    result = set()
    for t in tup1:
        for s in tup2:
            if t == s:
                result.add(t)
                break
    return result
