def tuple_intersection(tup1, tup2):
    # Convert tuples to sets to remove duplicates and perform intersection
    set1 = set(tup1)
    set2 = set(tup2)
    # Find the intersection of the two sets
    intersection = set1.intersection(set2)
    # Convert the intersection back to a tuple and return
    return tuple(intersection)

# Test cases
print(tuple_intersection([(3, 4), (5, 6), (9, 10), (4, 5)], [(5, 4), (3, 4), (6, 5), (9, 11)]))  # Expected output: {(4, 5), (3, 4), (5, 6)}
print(tuple_intersection([(4, 1), (7, 4), (11, 13), (17, 14)], [(1, 4), (7, 4), (16, 12), (10, 13)]))  # Expected output: {(4, 7), (1, 4)}
print(tuple_intersection([(2, 1), (3, 2), (1, 3), (1, 4)], [(11, 2), (2, 3), (6, 2), (1, 3)]))  # Expected output: {(1, 3), (2, 3)}
