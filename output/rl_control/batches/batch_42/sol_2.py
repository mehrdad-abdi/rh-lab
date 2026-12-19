def tuple_intersection(tup1, tup2):
    # Convert tuples to sets to remove duplicates and allow for set operations
    set1 = set(tup1)
    set2 = set(tup2)
    # Find the intersection of the sets
    intersection = set1 & set2
    # Convert the intersection set back to a tuple
    result = tuple(intersection)
    return result
