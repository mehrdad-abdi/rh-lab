from typing import List, Tuple, Set

def tuple_intersection(tuple_list1: List[Tuple[int]], tuple_list2: List[Tuple[int]]) -> Set[Tuple[int]]:
    """
    Finds the intersection of elements in two tuple lists, regardless of their order.
    
    Args:
    tuple_list1: First list of tuples.
    tuple_list2: Second list of tuples.
    
    Returns:
    A set of tuples representing the intersection of the two lists.
    """
    # Convert each list of tuples into a set of tuples for O(1) lookups
    set1 = set(tuple_list1)
    set2 = set(tuple_list2)
    
    # Find the intersection of the two sets
    intersection = set1 & set2
    
    return intersection
