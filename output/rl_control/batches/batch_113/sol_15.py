def tuple_intersection(tuple_list1, tuple_list2):
    """
    Find the intersection of tuples in two list, ignoring the order of elements within the tuples.
    
    Args:
    tuple_list1 (list of tuples): The first list of tuples.
    tuple_list2 (list of tuples): The second list of tuples.
    
    Returns:
    set of tuples: A set containing the tuples that are present in both input lists, with the order of elements within the tuples ignored.
    """
    # Convert each list of tuples to a set of frozensets to ignore order
    set1 = {frozenset(tup) for tup in tuple_list1}
    set2 = {frozenset(tup) for tup in tuple_list2}
    
    # Find the intersection of the two sets
    intersection_set = set1 & set2
    
    # Convert the frozenset back to a tuple
    intersection_tuples = {tuple(tup) for tup in intersection_set}
    
    return intersection_tuples

# Check function to verify the correctness of the solution
def check_function():
    assert tuple_intersection([(3, 4), (5, 6), (9, 10), (4, 5)], [(5, 4), (3, 4), (6, 5), (9, 11)]) == {(4, 5), (3, 4), (5, 6)}
    assert tuple_intersection([(4, 1), (7, 4), (11, 13), (17, 14)], [(1, 4), (7, 4), (16, 12), (10, 13)]) == {(4, 7), (1, 4)}
    assert tuple_intersection([(2, 1), (3, 2), (1, 3), (1, 4)], [(11, 2), (2, 3), (6, 2), (1, 3)]) == {(1, 3), (2, 3)}
    print("All test cases passed successfully.")

# Run the check function
check_function()
