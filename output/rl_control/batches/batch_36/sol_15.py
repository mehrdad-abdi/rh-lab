def tuple_intersection(tuple_list1, tuple_list2):
    # Convert each tuple in the lists to a set to remove duplicates
    set1 = set(tuple_list1)
    set2 = set(tuple_list2)
    
    # Find the intersection of the two sets
    result_set = set1 & set2
    
    # Convert the result set back to a tuple
    result = tuple(result_set)
    
    return result
