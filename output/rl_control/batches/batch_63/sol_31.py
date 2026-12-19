def tuple_intersection(tup1, tup2):
    result = set()
    for x, y in tup1:
        if x in tup2:
            result.add((x, y))
    for x, y in tup2:
        if x in tup1:
            result.add((x, y))
    return result
