def tuple_intersection(list1, list2):
    # Using set operations to find the intersection
    result = list(set(list1) & set(list2))
    return set(result)
