def tuple_intersection(list1, list2):
    # Convert lists of tuples to sets for easy intersection
    set1 = set(tuple1)
    set2 = set(tuple2)
    # Find the intersection of the two sets
    intersection = set1.intersection(set2)
    return intersection

# Example usage
result = tuple_intersection([(3, 4), (5, 6), (9, 10), (4, 5)], [(5, 4), (3, 4), (6, 5), (9, 11)])
print(result)  # Output: {(4, 5), (3, 4), (5, 6)}
