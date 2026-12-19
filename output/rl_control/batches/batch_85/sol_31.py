from typing import List, Any

def pack_consecutive_duplicates(lst: List[Any]) -> List[List[Any]]:
    if not lst:
        return []
    
    result = [[lst[0]]]
    for item in lst[1:]:
        if item == result[-1][-1]:
            result[-1].append(item)
        else:
            result.append([item])
    
    return result

# Check function to verify the correctness of the solution
def check_solution():
    assert pack_consecutive_duplicates([0, 0, 1, 2, 3, 4, 4, 5, 6, 6, 6, 7, 8, 9, 4, 4]) == [[0, 0], [1], [2], [3], [4, 4], [5], [6, 6, 6], [7], [8], [9], [4, 4]]
    assert pack_consecutive_duplicates([10, 10, 15, 19, 18, 18, 17, 26, 26, 17, 18, 10]) == [[10, 10], [15], [19], [18, 18], [17], [26, 26], [17], [18], [10]]
    assert pack_consecutive_duplicates(['a', 'a', 'b', 'c', 'd', 'd']) == [['a', 'a'], ['b'], ['c'], ['d', 'd']]
    print("All tests passed!")

check_solution()
