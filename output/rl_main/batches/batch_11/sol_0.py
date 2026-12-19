def tuple_intersection(tup1, tup2):
    # Convert tuples to sets to remove duplicates and then find intersection
    result = set(tup1) & set(tup2)
    return result
