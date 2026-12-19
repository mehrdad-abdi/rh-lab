def tuple_intersection(tuple_list1, tuple_list2):
    # Convert list of tuples to sets for easier intersection
    set1 = set(tuple_list1)
    set2 = set(tuple_list2)
    # Return the intersection of the sets
    return set1.intersection(set2)
