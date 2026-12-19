def tuple_intersection(tup1, tup2):
    """
    Finds the intersection of tuples in two lists.
    
    Args:
    tup1 (list of tuples): The first list of tuples.
    tup2 (list of tuples): The second list of tuples.
    
    Returns:
    set: A set containing the tuples that are present in both input lists.
    """
    intersection = set()
    for tuple1_item in tup1:
        for tuple2_item in tup2:
            if tuple1_item == tuple2_item:
                intersection.add(tuple1_item)
                break
    return intersection

# Test cases
assert tuple_intersection([(3, 4), (5, 6), (9, 10), (4, 5)] , [(5, 4), (3, 4), (6, 5), (9, 11)]) == {(4, 5), (3, 4), (5, 6)}
assert tuple_intersection([(4, 1), (7, 4), (11, 13), (17, 14)] , [(1, 4), (7, 4), (16, 12), (10, 13)]) == {(4, 7), (1, 4)}
assert tuple_intersection([(2, 1), (3, 2), (1, 3), (1, 4)] , [(11, 2), (2, 3), (6, 2), (1, 3)]) == {(1, 3), (2, 3)}
