from typing import List, Tuple

def pack_consecutive_duplicates(lst: List) -> List[Tuple]:
    """
    Packs consecutive duplicates of elements in a given list into sublists.
    
    Parameters:
    lst (List): The list of elements to be processed.
    
    Returns:
    List[Tuple]: A list of tuples, where each tuple contains consecutive duplicates.
    """
    if not lst:
        return []
    
    result = []
    current_sublist = [lst[0]]
    for i in range(1, len(lst)):
        if lst[i] == lst[i-1]:
            current_sublist.append(lst[i])
        else:
            result.append(tuple(current_sublist))
            current_sublist = [lst[i]]
    result.append(tuple(current_sublist))
    return result

# Check function to verify the correctness of the solution
def check_function():
    assert pack_consecutive_duplicates([0, 0, 1, 2, 3, 4, 4, 5, 6, 6, 6, 7, 8, 9, 4, 4])==[[0, 0], [1], [2], [3], [4, 4], [5], [6, 6, 6], [7], [8], [9], [4, 4]]
    assert pack_consecutive_duplicates([10, 10, 15, 19, 18, 18, 17, 26, 26, 17, 18, 10])==[[10, 10], [15], [19], [18, 18], [17], [26, 26], [17], [18], [10]]
    assert pack_consecutive_duplicates(['a', 'a', 'b', 'c', 'd', 'd'])==[['a', 'a'], ['b'], ['c'], ['d', 'd']]
    print("All tests passed!")

check_function()
