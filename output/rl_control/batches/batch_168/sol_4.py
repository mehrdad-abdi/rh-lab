def tuple_intersection(tup1, tup2):
    result = set()
    for tup in tup1:
        if tup in tup2:
            result.add(tup)
    return result
