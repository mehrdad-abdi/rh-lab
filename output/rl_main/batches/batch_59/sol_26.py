def tuple_intersection(tup_list1, tup_list2):
    result = set()
    for tuple1 in tup_list1:
        for tuple2 in tup_list2:
            if tuple1 == tuple2:
                result.add(tuple1)
    return result
