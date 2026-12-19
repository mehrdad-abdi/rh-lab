def tuple_intersection(list1, list2):
    result = set()
    for item1 in list1:
        for item2 in list2:
            if item1 == item2:
                result.add(item1)
                break
    return result
