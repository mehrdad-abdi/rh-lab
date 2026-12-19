from collections import Counter

def tuple_intersection(list1, list2):
    # Flatten both lists of tuples and count occurrences
    counter1 = Counter(item for sublist in list1 for item in sublist)
    counter2 = Counter(item for sublist in list2 for item in sublist)
    
    # Find the intersection of counts
    intersection_count = counter1 & counter2
    
    # Convert the intersection count back to a set of tuples
    intersection_set = {tuple(pair) for pair in intersection_count.items()}
    
    return intersection_set

# Test cases
assert tuple_intersection([(3, 4), (5, 6), (9, 10), (4, 5)] , [(5, 4), (3, 4), (6, 5), (9, 11)]) == {(4, 5), (3, 4), (5, 6)}
assert tuple_intersection([(4, 1), (7, 4), (11, 13), (17, 14)] , [(1, 4), (7, 4), (16, 12), (10, 13)]) == {(4, 7), (1, 4)}
assert tuple_intersection([(2, 1), (3, 2), (1, 3), (1, 4)] , [(11, 2), (2, 3), (6, 2), (1, 3)]) == {(1, 3), (2, 3)}
