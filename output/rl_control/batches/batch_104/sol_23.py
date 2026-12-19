from itertools import groupby

def pack_consecutive_duplicates(lst):
    """
    Packs consecutive duplicates of elements in a list into sublists.

    Parameters:
    lst (list): The input list containing elements.

    Returns:
    list: A list of sublists, each containing consecutive duplicates of the original elements.
    """
    result = []
    for key, group in groupby(lst):
        result.append(list(group))
    return result

# Check function to verify the correctness of the solution
def check_solution():
    assert pack_consecutive_duplicates([0, 0, 1, 2, 3, 4, 4, 5, 6, 6, 6, 7, 8, 9, 4, 4]) == [[0, 0], [1], [2], [3], [4, 4], [5], [6, 6, 6], [7], [8], [9], [4, 4]]
    assert pack_consecutive_duplicates([10, 10, 15, 19, 18, 18, 17, 26, 26, 17, 18, 10]) == [[10, 10], [15], [19], [18, 18], [17], [26, 26], [17], [18], [10]]
    assert pack_consecutive_duplicates(['a', 'a', 'b', 'c', 'd', 'd']) == [['a', 'a'], ['b'], ['c'], ['d', 'd']]
    print("All tests passed!")

check_solution()
