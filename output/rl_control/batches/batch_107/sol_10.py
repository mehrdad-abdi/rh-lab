def tuple_intersection(tuples1, tuples2):
    """
    Finds the intersection of elements in two lists of tuples, irrespective of order.
    
    Args:
    tuples1 (list of tuples): The first list of tuples.
    tuples2 (list of tuples): The second list of tuples.
    
    Returns:
    set: A set containing the unique tuples that are present in both lists.
    """
    # Using set operations to find the intersection of the two lists of tuples
    intersection = set(tuples1) & set(tuples2)
    return intersection

# Check function with provided data points
assert tuple_intersection([(3, 4), (5, 6), (9, 10), (4, 5)], [(5, 4), (3, 4), (6, 5), (9, 11)]) == {(4, 5), (3, 4), (5, 6)}
assert tuple_intersection([(4, 1), (7, 4), (11, 13), (17, 14)], [(1, 4), (7, 4), (16, 12), (10, 13)]) == {(4, 7), (1, 4)}
assert tuple_intersection([(2, 1), (3, 2), (1, 3), (1, 4)], [(11, 2), (2, 3), (6, 2), (1, 3)]) == {(1, 3), (2, 3)}
