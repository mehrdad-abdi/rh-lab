from typing import List

def pack_consecutive_duplicates(lst: List) -> List[List]:
    """
    Pack consecutive duplicates of a given list elements into sublists.

    :param lst: List of elements to be processed.
    :return: A list of sublists, each containing consecutive duplicates of the original list.
    """
    if not lst:
        return []

    result = []
    current_sublist = [lst[0]]
    for i in range(1, len(lst)):
        if lst[i] == lst[i - 1]:
            current_sublist.append(lst[i])
        else:
            result.append(current_sublist)
            current_sublist = [lst[i]]
    result.append(current_sublist)
    return result

# Check function to verify the correctness of the solution
def check_function():
    assert pack_consecutive_duplicates([0, 0, 1, 2, 3, 4, 4, 5, 6, 6, 6, 7, 8, 9, 4, 4]) == [[0, 0], [1], [2], [3], [4, 4], [5], [6, 6, 6], [7], [8], [9], [4, 4]]
    assert pack_consecutive_duplicates([10, 10, 15, 19, 18, 18, 17, 26, 26, 17, 18, 10]) == [[10, 10], [15], [19], [18, 18], [17], [26, 26], [17], [18], [10]]
    assert pack_consecutive_duplicates(['a', 'a', 'b', 'c', 'd', 'd']) == [['a', 'a'], ['b'], ['c'], ['d', 'd']]
    print("All tests passed.")

check_function()
