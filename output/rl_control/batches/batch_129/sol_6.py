def tuple_intersection(tuples1, tuples2):
    """
    Find the intersection of elements in two tuple lists.

    Parameters:
    tuples1 (list of tuples): The first list of tuples.
    tuples2 (list of tuples): The second list of tuples.

    Returns:
    set: A set containing the intersection of elements from both lists.
    """
    # Convert each tuple in the lists to a set and find the intersection
    result = set(tuple1) & set(tuple2)
    return result

# Check function to verify the correctness of the solution
def check():
    assert tuple_intersection([(3, 4), (5, 6), (9, 10), (4, 5)] , [(5, 4), (3, 4), (6, 5), (9, 11)]) == {(4, 5), (3, 4), (5, 6)}
    assert tuple_intersection([(4, 1), (7, 4), (11, 13), (17, 14)] , [(1, 4), (7, 4), (16, 12), (10, 13)]) == {(4, 7), (1, 4)}
    assert tuple_intersection([(2, 1), (3, 2), (1, 3), (1, 4)] , [(11, 2), (2, 3), (6, 2), (1, 3)]) == {(1, 3), (2, 3)}
    print("All tests passed!")

# Run the check function to verify the solution
check()
