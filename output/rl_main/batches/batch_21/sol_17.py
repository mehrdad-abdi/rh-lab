def tuple_intersection(list1, list2):
    result = set()
    for tup in list1:
        if tup in list2:
            result.add(tup)
    return result
