def tuple_intersection(list1, list2):
    result = set()
    for item in list1:
        if item in list2:
            result.add(item)
    return result
