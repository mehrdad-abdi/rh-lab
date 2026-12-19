def tuple_intersection(tuple_list1, tuple_list2):
    result = set()
    for t1 in tuple_list1:
        for t2 in tuple_list2:
            if t1 == t2:
                result.add(t1)
    return result
