def tuple_intersection(tup1, tup2):
    result = set()
    for item in tup1:
        if item in tup2:
            result.add(item)
    return result
