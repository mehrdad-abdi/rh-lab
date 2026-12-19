from typing import List, Tuple

def tuple_intersection(tuple_list1: List[Tuple[int, int]], tuple_list2: List[Tuple[int, int]]) -> Set[Tuple[int, int]]:
    # Convert the list of tuples to a set of tuples to remove duplicates and to facilitate intersection
    set1 = set(tuple_list1)
    set2 = set(tuple_list2)
    
    # Find the intersection of the two sets
    intersection_set = set1.intersection(set2)
    
    # Convert the set back to a list of tuples
    intersection_list = list(intersection_set)
    
    # Return the list of tuples as the result
    return intersection_list
