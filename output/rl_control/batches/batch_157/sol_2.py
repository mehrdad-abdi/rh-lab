from typing import List, Tuple, Set

def tuple_intersection(tup1: List[Tuple[int, int]], tup2: List[Tuple[int, int]]) -> Set[Tuple[int, int]]:
    # Convert tuples to sets for efficient intersection
    set1 = set(tup1)
    set2 = set(tup2)
    
    # Compute the intersection of the two sets
    result = set1.intersection(set2)
    
    return result

# Check function with provided data points
assert tuple_intersection([(3, 4), (5, 6), (9, 10), (4, 5)], [(5, 4), (3, 4), (6, 5), (9, 11)]) == {(4, 5), (3, 4), (5, 6)}
assert tuple_intersection([(4, 1), (7, 4), (11, 13), (17, 14)], [(1, 4), (7, 4), (16, 12), (10, 13)]) == {(4, 7), (1, 4)}
assert tuple_intersection([(2, 1), (3, 2), (1, 3), (1, 4)], [(11, 2), (2, 3), (6, 2), (1, 3)]) == {(1, 3), (2, 3)}
