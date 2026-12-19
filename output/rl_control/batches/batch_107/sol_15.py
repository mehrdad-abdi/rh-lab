def tuple_intersection(tup1, tup2):
    """
    Finds the intersection of elements in two tuple lists, ignoring the order of elements within each tuple.

    Args:
    tup1: First tuple list containing tuples.
    tup2: Second tuple list containing tuples.

    Returns:
    A set containing tuples that are common to both input tuple lists.
    """
    # Convert each tuple list to a set of frozensets to ignore order of elements within the tuples
    set1 = {frozenset(tup) for tup in tup1}
    set2 = {frozenset(tup) for tup in tup2}
    
    # Find the intersection of the two sets
    common_tuples = set1.intersection(set2)
    
    # Convert the frozenset back to tuples
    intersection_set = {tuple(tup) for tup in common_tuples}
    
    return intersection_set

# Check function to verify the correctness of the solution
def check_function():
    assert tuple_intersection([(3, 4), (5, 6), (9, 10), (4, 5)], [(5, 4), (3, 4), (6, 5), (9, 11)]) == {(4, 5), (3, 4), (5, 6)}
    assert tuple_intersection([(4, 1), (7, 4), (11, 13), (17, 14)], [(1, 4), (7, 4), (16, 12), (10, 13)]) == {(4, 7), (1, 4)}
    assert tuple_intersection([(2, 1), (3, 2), (1, 3), (1, 4)], [(11, 2), (2, 3), (6, 2), (1, 3)]) == {(1, 3), (2, 3)}
    print("All tests passed!")

# Run the check function
check_function()
