def tuple_intersection(tuple_list1, tuple_list2):
    # Convert each tuple in the list to a set to remove duplicates
    set1 = {tuple(sorted(tup)) for tup in tuple_list1}
    set2 = {tuple(sorted(tup)) for tup in tuple_list2}
    
    # Find the intersection of the two sets
    intersection = set1.intersection(set2)
    
    # Convert the intersection set back to a list of tuples
    result = [tuple(sorted(tup)) for tup in intersection]
    
    return result
