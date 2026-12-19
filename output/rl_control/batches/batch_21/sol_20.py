def tuple_intersection(tup1, tup2):
    # Convert each tuple in the list to a set to remove duplicates and for efficient intersection
    set1 = set(tup1)
    set2 = set(tup2)
    # Find the intersection of the two sets
    intersection = set1 & set2
    # Convert the intersection set back to a tuple and return it
    return tuple(intersection)
