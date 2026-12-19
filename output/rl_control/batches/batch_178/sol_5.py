from typing import List, Tuple, Set

def tuple_intersection(tuple_list1: List[Tuple[int]], tuple_list2: List[Tuple[int]]) -> Set[Tuple[int]]:
    result = set()
    for tuple1 in tuple_list1:
        for tuple2 in tuple_list2:
            if set(tuple1) & set(tuple2) != set():
                result.add(tuple1)
                break
    return result
