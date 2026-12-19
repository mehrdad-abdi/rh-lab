from typing import List, Tuple, Set

def tuple_intersection(list1: List[Tuple[int, int]], list2: List[Tuple[int, int]]) -> Set[Tuple[int, int]]:
    result = set()
    for tuple1 in list1:
        for tuple2 in list2:
            if tuple1 == tuple2:
                result.add(tuple1)
    return result
