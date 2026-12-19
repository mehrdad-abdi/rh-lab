def tuple_intersection(tuple_list1, tuple_list2):
    intersection_set = set()
    for tuple1 in tuple_list1:
        for tuple2 in tuple_list2:
            if tuple1 == tuple2:
                intersection_set.add(tuple1)
                break
    return intersection_set
