def tuple_intersection(list1, list2):
    return set.intersection(map(tuple, list1), map(tuple, list2))
