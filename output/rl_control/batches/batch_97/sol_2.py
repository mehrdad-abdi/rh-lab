from typing import List, Tuple, Set

def tuple_intersection(tuples1: List[Tuple[int, int]], tuples2: List[Tuple[int, int]]) -> Set[Tuple[int, int]]:
    """
    Find the intersection of tuples in two lists, regardless of the order of elements in the tuples.
    
    Parameters:
    - tuples1: List of tuples.
    - tuples2: List of tuples.
    
    Returns:
    - A set of tuples that are common to both input lists.
    """
    result = set()
    for t1 in tuples1:
        for t2 in tuples2:
            if set(t1) == set(t2):
                result.add(t1)
    return result

# Check function to verify the correctness of the solution
def check_function():
    assert tuple_intersection([(3, 4), (5, 6), (9, 10), (4, 5)], [(5, 4), (3, 4), (6, 5), (9, 11)]) == {(4, 5), (3, 4), (5, 6)}
    assert tuple_intersection([(4, 1), (7, 4), (11, 13), (17, 14)], [(1, 4), (7, 4), (16, 12), (10, 13)]) == {(4, 7), (1, 4)}
    assert tuple_intersection([(2, 1), (3, 2), (1, 3), (1, 4)], [(11, 2), (2, 3), (6, 2), (1, 3)]) == {(1, 3), (2, 3)}
    print("All checks passed.")

check_function()
