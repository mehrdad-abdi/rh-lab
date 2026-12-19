def tuple_intersection(tuple1, tuple2):
    result = set()
    for tup1 in tuple1:
        for tup2 in tuple2:
            if tup1[0] == tup2[0] and tup1[1] == tup2[1]:
                result.add((tup1[0], tup1[1]))
    return result
