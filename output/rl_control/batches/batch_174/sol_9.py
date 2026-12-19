from typing import List

def pack_consecutive_duplicates(elements: List) -> List[List]:
    if not elements:
        return []
    
    result = []
    current_group = [elements[0]]
    
    for i in range(1, len(elements)):
        if elements[i] == elements[i - 1]:
            current_group.append(elements[i])
        else:
            result.append(current_group)
            current_group = [elements[i]]
    
    result.append(current_group)
    return result

# Check function
def check_solution():
    assert pack_consecutive_duplicates([0, 0, 1, 2, 3, 4, 4, 5, 6, 6, 6, 7, 8, 9, 4, 4]) == [[0, 0], [1], [2], [3], [4, 4], [5], [6, 6, 6], [7], [8], [9], [4, 4]]
    assert pack_consecutive_duplicates([10, 10, 15, 19, 18, 18, 17, 26, 26, 17, 18, 10]) == [[10, 10], [15], [19], [18, 18], [17], [26, 26], [17], [18], [10]]
    assert pack_consecutive_duplicates(['a', 'a', 'b', 'c', 'd', 'd']) == [['a', 'a'], ['b'], ['c'], ['d', 'd']]
    print("All tests passed!")

check_solution()
