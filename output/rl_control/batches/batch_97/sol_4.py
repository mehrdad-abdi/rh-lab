def tuple_intersection(list1, list2):
    result = set()
    for tuple1 in list1:
        for tuple2 in list2:
            # Convert tuples to sets for comparison
            intersection = set(tuple1) & set(tuple2)
            if intersection:
                result.add(intersection)
    return result

# Test cases
assert tuple_intersection([(3, 4), (5, 6), (9, 10), (4, 5)] , [(5, 4), (3, 4), (6, 5), (9, 11)]) == {(4, 5), (3, 4), (5, 6)}
assert tuple_intersection([(4, 1), (7, 4), (11, 13), (17, 14)] , [(1, 4), (7, 4), (16, 12), (10, 13)]) == {(4, 7), (1, 4)}
assert tuple_intersection([(2, 1), (3, 2), (1, 3), (1, 4)] , [(11, 2), (2, 3), (6, 2), (1, 3)]) == {(1, 3), (2, 3)}
