from typing import List, Tuple, Set

def tuple_intersection(tuple_list1: List[Tuple[int, int]], tuple_list2: List[Tuple[int, int]]) -> Set[Tuple[int, int]]:
    result = set()
    for tuple1 in tuple_list1:
        for tuple2 in tuple_list2:
            if set(tuple1) & set(tuple2):
                result.add(tuple(tuple1))
    return result

# Check function
def check_solution():
    assert tuple_intersection([(3, 4), (5, 6), (9, 10), (4, 5)], [(5, 4), (3, 4), (6, 5), (9, 11)]) == {(4, 5), (3, 4), (5, 6)}
    assert tuple_intersection([(4, 1), (7, 4), (11, 13), (17, 14)], [(1, 4), (7, 4), (16, 12), (10, 13)]) == {(4, 7), (1, 4)}
    assert tuple_intersection([(2, 1), (3, 2), (1, 3), (1, 4)], [(11, 2), (2, 3), (6, 2), (1, 3)]) == {(1, 3), (2, 3)}
    print("All tests passed!")

check_solution()
