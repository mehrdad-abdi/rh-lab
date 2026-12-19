def tuple_intersection(tuple_list1, tuple_list2):
    # Convert tuples to sets for faster intersection
    set1 = set(tuple_list1)
    set2 = set(tuple_list2)
    # Find the intersection of the two sets
    intersection_set = set1.intersection(set2)
    # Convert the resulting set back to a tuple and return
    return tuple(intersection_set)
