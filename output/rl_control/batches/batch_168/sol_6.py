def tuple_intersection(tuples1, tuples2):
    # Convert each tuple in the lists to a set for easy comparison
    set1 = {tuple(item) for item in tuples1}
    set2 = {tuple(item) for item in tuples2}
    
    # Find the intersection of the two sets
    intersection_set = set1 & set2
    
    # Convert the intersection set back to a tuple
    intersection_tuple = tuple(intersection_set)
    
    return intersection_tuple

# Test the function with the provided examples
assert tuple_intersection([(3, 4), (5, 6), (9, 10), (4, 5)] , [(5, 4), (3, 4), (6, 5), (9, 11)]) == {(4, 5), (3, 4), (5, 6)}
assert tuple_intersection([(4, 1), (7, 4), (11, 13), (17, 14)] , [(1, 4), (7, 4), (16, 12), (10, 13)]) == {(4, 7), (1, 4)}
assert tuple_intersection([(2, 1), (3, 2), (1, 3), (1, 4)] , [(11, 2), (2, 3), (6, 2), (1, 3)]) == {(1, 3), (2, 3)}
