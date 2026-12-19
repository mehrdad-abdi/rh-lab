def tuple_intersection(tup_list1, tup_list2):
    """
    Find the tuple intersection of elements in the given tuple list irrespective of their order.
    
    :param tup_list1: First list of tuples
    :param tup_list2: Second list of tuples
    :return: A set containing the common tuples between the two lists
    """
    result = set()
    for tup1 in tup_list1:
        for tup2 in tup_list2:
            if tup1 == tuple(sorted(tup2)):
                result.add(tup1)
                break
    return result

# Test cases
assert tuple_intersection([(3, 4), (5, 6), (9, 10), (4, 5)] , [(5, 4), (3, 4), (6, 5), (9, 11)]) == {(4, 5), (3, 4), (5, 6)}
assert tuple_intersection([(4, 1), (7, 4), (11, 13), (17, 14)] , [(1, 4), (7, 4), (16, 12), (10, 13)]) == {(4, 7), (1, 4)}
assert tuple_intersection([(2, 1), (3, 2), (1, 3), (1, 4)] , [(11, 2), (2, 3), (6, 2), (1, 3)]) == {(1, 3), (2, 3)}
