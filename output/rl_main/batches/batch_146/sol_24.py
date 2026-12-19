def tuple_intersection(list1, list2):
    result = set()
    for t1 in list1:
        for t2 in list2:
            if t1 == t2:
                result.add(t1)
                break
    return result
