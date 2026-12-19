def tuple_intersection(list1, list2):
    return set.intersection(*map(set, (list1, list2)))
