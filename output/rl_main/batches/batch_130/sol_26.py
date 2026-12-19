def tuple_intersection(tup1, tup2):
    result = set()
    for t in tup1:
        for other_t in tup2:
            if t == other_t:
                result.add(t)
    return result
