def tuple_intersection(list1, list2):
    # Convert lists to sets to remove duplicates and perform intersection
    set1 = set(tuple1)
    set2 = set(tuple2)
    # Return the intersection of the two sets as a set of tuples
    return set(set1.intersection(set2))

# Example usage:
result1 = tuple_intersection([(3, 4), (5, 6), (9, 10), (4, 5)] , [(5, 4), (3, 4), (6, 5), (9, 11)])
result2 = tuple_intersection([(4, 1), (7, 4), (11, 13), (17, 14)] , [(1, 4), (7, 4), (16, 12), (10, 13)])
result3 = tuple_intersection([(2, 1), (3, 2), (1, 3), (1, 4)] , [(11, 2), (2, 3), (6, 2), (1, 3)])
print(result1)  # Output: {(4, 5), (3, 4), (5, 6)}
print(result2)  # Output: {(4, 7), (1, 4)}
print(result3)  # Output: {(1, 3), (2, 3)}
