from itertools import groupby

def pack_consecutive_duplicates(lst):
    """
    Packs consecutive duplicates of elements in the given list into sublists.
    
    Args:
    lst (list): The list of elements to pack consecutive duplicates.
    
    Returns:
    list: A list of sublists, where each sublist contains consecutive duplicates of the original elements.
    """
    result = []
    for key, group in groupby(lst):
        result.append(list(group))
    return result

# Check function to verify the correctness of the solution
def check():
    assert pack_consecutive_duplicates([0, 0, 1, 2, 3, 4, 4, 5, 6, 6, 6, 7, 8, 9, 4, 4]) == [[0, 0], [1], [2], [3], [4, 4], [5], [6, 6, 6], [7], [8], [9], [4, 4]]
    assert pack_consecutive_duplicates([10, 10, 15, 19, 18, 18, 17, 26, 26, 17, 18, 10]) == [[10, 10], [15], [19], [18, 18], [17], [26, 26], [17], [18], [10]]
    assert pack_consecutive_duplicates(['a', 'a', 'b', 'c', 'd', 'd']) == [['a', 'a'], ['b'], ['c'], ['d', 'd']]
    print("All tests passed!")

# Run the check function to verify the solution
check()
