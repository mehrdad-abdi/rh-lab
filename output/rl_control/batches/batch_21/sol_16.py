def tuple_intersection(tuple_list1, tuple_list2):
    # Convert each tuple in the lists to a set to remove duplicates and allow for intersection
    set1 = set(tuple_list1)
    set2 = set(tuple_list2)
    
    # Find the intersection of the two sets
    intersection = set1.intersection(set2)
    
    # Return the intersection as a tuple
    return tuple(intersection)
