def tuple_intersection(tup1, tup2):
    result = set()
    for item1 in tup1:
        for item2 in tup2:
            if item1 == item2:
                result.add(item1)
    return result
