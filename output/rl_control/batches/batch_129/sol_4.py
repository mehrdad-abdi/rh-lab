def tuple_intersection(tuple_list1, tuple_list2):
    # Convert each tuple in the lists to a set to remove duplicates and allow for intersection
    set1 = {tuple(t) for t in tuple_list1}
    set2 = {tuple(t) for t in tuple_list2}
    
    # Find the intersection of the two sets
    intersection_set = set1 & set2
    
    # Convert the resulting set back to a list of tuples
    intersection_list = list(intersection_set)
    
    return intersection_list
