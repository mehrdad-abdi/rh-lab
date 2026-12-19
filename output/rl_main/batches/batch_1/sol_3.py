def tuple_intersection(tuples1, tuples2):
    # Use set intersection to find common tuples
    intersection = set(tuples1) & set(tuples2)
    return intersection
