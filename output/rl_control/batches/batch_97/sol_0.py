from collections import Counter

def tuple_intersection(tuples1, tuples2):
    # Convert tuples to sets of elements for easy intersection
    set1 = set(tuple(item) for item in tuples1)
    set2 = set(tuple(item) for item in tuples2)
    
    # Find the intersection of both sets
    intersection_set = set1.intersection(set2)
    
    # Convert the intersection set back to a list of tuples
    intersection_list = list(intersection_set)
    
    # Convert each tuple back to a tuple of integers
    result = [tuple(map(int, item)) for item in intersection_list]
    
    return set(result)

# Check function with provided data points
def check_solution():
    assert tuple_intersection([(3, 4), (5, 6), (9, 10), (4, 5)], [(5, 4), (3, 4), (6, 5), (9, 11)]) == {(4, 5), (3, 4), (5, 6)}
    assert tuple_intersection([(4, 1), (7, 4), (11, 13), (17, 14)], [(1, 4), (7, 4), (16, 12), (10, 13)]) == {(4, 7), (1, 4)}
    assert tuple_intersection([(2, 1), (3, 2), (1, 3), (1, 4)], [(11, 2), (2, 3), (6, 2), (1, 3)]) == {(1, 3), (2, 3)}
    print("All tests passed!")

check_solution()
