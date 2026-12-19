def tuple_intersection(tup1, tup2):
    result = set()
    for tuple1_item in tup1:
        for tuple2_item in tup2:
            if tuple1_item == tuple2_item:
                result.add(tuple1_item)
                break
    return result
