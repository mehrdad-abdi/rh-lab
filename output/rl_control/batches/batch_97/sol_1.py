def tuple_intersection(list1, list2):
    result = set()
    for tuple1 in list1:
        for tuple2 in list2:
            if tuple1 == tuple2 or tuple2 == (tuple1[1], tuple1[0]):
                result.add(tuple1)
    return result
