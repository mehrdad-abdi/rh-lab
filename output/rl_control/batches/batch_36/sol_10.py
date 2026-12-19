def tuple_intersection(tup1, tup2):
    # Convert tuples to sets to remove duplicates and find intersection
    set1 = set(tup1)
    set2 = set(tup2)
    intersection = set1.intersection(set2)
    return intersection
