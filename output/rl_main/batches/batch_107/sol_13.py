def tuple_intersection(tuple_list1, tuple_list2):
    result = set()
    for tuple1 in tuple_list1:
        for tuple2 in tuple_list2:
            if tuple1 == tuple2:
                result.add(tuple1)
                break
    return result
