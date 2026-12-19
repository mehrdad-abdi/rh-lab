def tuple_intersection(tup1, tup2):
    """
    Find the tuple intersection of elements in the given tuple list irrespective of their order.
    """
    # Convert the tuples into sets to remove duplicates and perform intersection
    set1 = set(tup1)
    set2 = set(tup2)
    # Perform intersection and return the result as a set
    result = set1.intersection(set2)
    return result
