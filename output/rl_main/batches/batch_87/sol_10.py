from typing import List, Tuple, Set

def tuple_intersection(tup1: List[Tuple[int]], tup2: List[Tuple[int]]) -> Set[Tuple[int]]:
    result = set()
    for t1 in tup1:
        for t2 in tup2:
            if t1 == t2:
                result.add(t1)
    return result
