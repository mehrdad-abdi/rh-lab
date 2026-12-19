def tuple_intersection(tuples1, tuples2):
    return tuple(set(t1) & set(t2) for t1 in tuples1 for t2 in tuples2)
