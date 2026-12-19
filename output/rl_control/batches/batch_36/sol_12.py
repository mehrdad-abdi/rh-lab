def tuple_intersection(list1, list2):
    result = set()
    for tuple1 in list1:
        for tuple2 in list2:
            if tuple1[0] == tuple2[0] and tuple1[1] == tuple2[1]:
                result.add(tuple1)
                break
    return result
