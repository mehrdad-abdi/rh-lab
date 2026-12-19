def tuple_intersection(tup_list1, tup_list2):
    # Convert the tuples into sets to remove duplicates and allow intersection
    set1 = set(tuple_list1)
    set2 = set(tuple_list2)
    # Find the intersection of the two sets
    intersection = set1 & set2
    # Convert the intersection set back into a list of tuples
    result = list(intersection)
    # Return the result
    return result
