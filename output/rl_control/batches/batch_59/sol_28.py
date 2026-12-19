def tuple_intersection(tuple_list1, tuple_list2):
    # Convert each tuple in the lists to a set to remove duplicates and allow for intersection
    set1 = {tuple(item) for item in tuple_list1}
    set2 = {tuple(item) for item in tuple_list2}
    
    # Find the intersection of the two sets
    result = set1 & set2
    
    # Convert the result back to a list of tuples
    return list(result)

# Test cases
assert tuple_intersection([(3, 4), (5, 6), (9, 10), (4, 5)] , [(5, 4), (3, 4), (6, 5), (9, 11)]) == {(4, 5), (3, 4), (5, 6)}
assert tuple_intersection([(4, 1), (7, 4), (11, 13), (17, 14)] , [(1, 4), (7, 4), (16, 12), (10, 13)]) == {(4, 7), (1, 4)}
assert tuple_intersection([(2, 1), (3, 2), (1, 3), (1, 4)] , [(11, 2), (2, 3), (6, 2), (1, 3)]) == {(1, 3), (2, 3)}
