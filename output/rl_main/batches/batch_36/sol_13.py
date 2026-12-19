from typing import List, Tuple

def tuple_intersection(tup1: List[Tuple[int, int]], tup2: List[Tuple[int, int]]) -> Set[Tuple[int, int]]:
    result = set(tup1) & set(tup2)
    return result
