def tuple_intersection(tup1, tup2):
    # Convert each tuple to a set to remove duplicates and allow for intersection
    set1 = set(tup1)
    set2 = set(tup2)
    
    # Find the intersection of the two sets
    result = set1.intersection(set2)
    
    # Convert the result back to a tuple and return it
    return tuple(result)
