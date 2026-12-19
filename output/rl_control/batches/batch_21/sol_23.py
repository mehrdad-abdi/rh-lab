def tuple_intersection(tup_list1, tup_list2):
    # Convert each tuple in the lists to a set to remove duplicates and allow set operations
    set1 = set(tup_list1)
    set2 = set(tup_list2)
    
    # Use the intersection method to find common elements between the two sets
    common_elements = set1.intersection(set2)
    
    # Convert the set of common elements back to a tuple and return it
    return tuple(common_elements)
