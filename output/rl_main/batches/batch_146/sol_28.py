def tuple_intersection(tuples_list1, tuples_list2):
    result = set()
    for tuple1 in tuples_list1:
        for tuple2 in tuples_list2:
            if tuple1 == tuple2:
                result.add(tuple1)
                break
    return result
