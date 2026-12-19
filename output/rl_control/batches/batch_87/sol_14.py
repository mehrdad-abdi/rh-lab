def tuple_intersection(list1, list2):
    result = set()
    for tuple1 in list1:
        for tuple2 in list2:
            if set(tuple1) & set(tuple2):
                result.add(tuple1)
                break
    return result
