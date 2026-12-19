def tuple_intersection(list1, list2):
    result = set()
    for t1 in list1:
        for t2 in list2:
            if set(t1) & set(t2):
                result.add(tuple(sorted(set(t1) & set(t2))))
    return result
