def tuple_intersection(tuples1, tuples2):
    # Convert each tuple in the lists to a set to remove duplicates and then find the intersection
    intersection = set(tuples1) & set(tuples2)
    return intersection
