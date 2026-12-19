def tuple_intersection(lst1, lst2):
    # Convert tuples in lists to sets for intersection
    set1 = set(tuple1)
    set2 = set(tuple2)
    # Find the intersection of the two sets
    result = set1.intersection(set2)
    # Convert the result back to a tuple
    return tuple(result)
