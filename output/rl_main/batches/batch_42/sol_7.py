def tuple_intersection(tup1, tup2):
    result = set()
    for tuple1_elem in tup1:
        for tuple2_elem in tup2:
            if tuple1_elem == tuple2_elem:
                result.add(tuple1_elem)
    return result
