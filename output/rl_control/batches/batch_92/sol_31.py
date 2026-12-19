from typing import List, Any

def pack_consecutive_duplicates(arr: List[Any]) -> List[List[Any]]:
    if not arr:
        return []
    
    result = []
    current_sublist = [arr[0]]
    for i in range(1, len(arr)):
        if arr[i] == current_sublist[-1]:
            current_sublist.append(arr[i])
        else:
            result.append(current_sublist)
            current_sublist = [arr[i]]
    result.append(current_sublist)
    return result

# Check function with provided data points
assert pack_consecutive_duplicates([0, 0, 1, 2, 3, 4, 4, 5, 6, 6, 6, 7, 8, 9, 4, 4])==[[0, 0], [1], [2], [3], [4, 4], [5], [6, 6, 6], [7], [8], [9], [4, 4]]
assert pack_consecutive_duplicates([10, 10, 15, 19, 18, 18, 17, 26, 26, 17, 18, 10])==[[10, 10], [15], [19], [18, 18], [17], [26, 26], [17], [18], [10]]
assert pack_consecutive_duplicates(['a', 'a', 'b', 'c', 'd', 'd'])==[['a', 'a'], ['b'], ['c'], ['d', 'd']]
