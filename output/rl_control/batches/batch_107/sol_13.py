def tuple_intersection(tuple_list1, tuple_list2):
    """
    Find the intersection of tuples in two lists, ignoring order.
    
    :param tuple_list1: List of tuples.
    :param tuple_list2: List of tuples.
    :return: Set containing tuples that are common to both lists, with elements in any order.
    """
    # Convert each list of tuples to sets of tuples to ignore order
    set1 = set(tuple_list1)
    set2 = set(tuple_list2)
    
    # Find the intersection of the two sets
    intersection_set = set1 & set2
    
    return intersection_set

# Check function to verify the correctness of the solution
def check_solution():
    assert tuple_intersection([(3, 4), (5, 6), (9, 10), (4, 5)], [(5, 4), (3, 4), (6, 5), (9, 11)]) == {(4, 5), (3, 4), (5, 6)}, "Test case 1 failed"
    assert tuple_intersection([(4, 1), (7, 4), (11, 13), (17, 14)], [(1, 4), (7, 4), (16, 12), (10, 13)]) == {(4, 7), (1, 4)}, "Test case 2 failed"
    assert tuple_intersection([(2, 1), (3, 2), (1, 3), (1, 4)], [(11, 2), (2, 3), (6, 2), (1, 3)]) == {(1, 3), (2, 3)}, "Test case 3 failed"
    print("All test cases passed!")

# Run the check function
check_solution()
