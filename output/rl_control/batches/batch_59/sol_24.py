def tuple_intersection(list1, list2):
    # Convert tuples to sets for easier intersection operation
    set1 = set(tuple1)
    set2 = set(tuple2)
    # Perform intersection and convert back to tuple
    result = tuple(set1 & set2)
    return result
