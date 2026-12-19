def tuple_intersection(tup1, tup2):
    result = set()
    for elem1 in tup1:
        for elem2 in tup2:
            if elem1 == elem2:
                result.add(elem1)
    return result
