def tuple_intersection(tuple_list1, tuple_list2):
    intersection = set()
    for tuple1 in tuple_list1:
        for tuple2 in tuple_list2:
            if tuple1 == tuple2 or tuple1[::-1] == tuple2[::-1]:
                intersection.add(tuple1)
                break
    return intersection
