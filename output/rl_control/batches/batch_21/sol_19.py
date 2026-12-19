def tuple_intersection(list1, list2):
    # Convert each tuple in the lists to a set for easier comparison
    set1 = {tuple(t) for t in list1}
    set2 = {tuple(t) for t in list2}
    
    # Find the intersection of the two sets
    intersection_set = set1 & set2
    
    # Convert the intersection set back to a list of tuples
    intersection_list = [tuple(t) for t in intersection_set]
    
    return intersection_list
