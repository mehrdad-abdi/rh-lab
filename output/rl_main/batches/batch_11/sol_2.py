def tuple_intersection(tup_list1, tup_list2):
    # Convert the tuples into sets to remove duplicates and allow intersection
    set1 = set(tup_list1)
    set2 = set(tup_list2)
    # Find the intersection of the two sets
    intersection = set1.intersection(set2)
    # Convert the intersection set back to a list of tuples
    return list(intersection)
