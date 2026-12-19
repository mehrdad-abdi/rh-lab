def tuple_intersection(list1, list2):
    # Convert lists of tuples to sets of tuples for easy intersection
    set1 = set(tuple(item) for item in list1)
    set2 = set(tuple(item) for item in list2)
    
    # Find the intersection of the two sets
    intersection_set = set1 & set2
    
    # Convert the resulting set back to a list of tuples
    intersection_list = list(intersection_set)
    
    return intersection_list

# Test cases
print(tuple_intersection([(3, 4), (5, 6), (9, 10), (4, 5)], [(5, 4), (3, 4), (6, 5), (9, 11)]))  # {(4, 5), (3, 4), (5, 6)}
print(tuple_intersection([(4, 1), (7, 4), (11, 13), (17, 14)], [(1, 4), (7, 4), (16, 12), (10, 13)]))  # {(4, 7), (1, 4)}
print(tuple_intersection([(2, 1), (3, 2), (1, 3), (1, 4)], [(11, 2), (2, 3), (6, 2), (1, 3)]))  # {(1, 3), (2, 3)}
