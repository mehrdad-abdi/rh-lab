def tuple_intersection(tup1, tup2):
    # Convert tuples to sets to remove duplicates and allow for intersection
    set1 = set(tup1)
    set2 = set(tup2)
    # Find the intersection of the sets
    result = set1.intersection(set2)
    # Convert the resulting set back to a tuple
    return tuple(result)
