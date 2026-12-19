from itertools import groupby

def pack_consecutive_duplicates(lst):
    """
    Pack consecutive duplicates of a given list elements into sublists.
    
    Parameters:
    lst (list): The list of elements to process.
    
    Returns:
    list: A list of sublists, where each sublist contains consecutive duplicates of the original list elements.
    """
    result = []
    for key, group in groupby(lst):
        result.append(list(group))
    return result

# Check function with provided data points
assert pack_consecutive_duplicates([0, 0, 1, 2, 3, 4, 4, 5, 6, 6, 6, 7, 8, 9, 4, 4]) == [[0, 0], [1], [2], [3], [4, 4], [5], [6, 6, 6], [7], [8], [9], [4, 4]]
assert pack_consecutive_duplicates([10, 10, 15, 19, 18, 18, 17, 26, 26, 17, 18, 10]) == [[10, 10], [15], [19], [18, 18], [17], [26, 26], [17], [18], [10]]
assert pack_consecutive_duplicates(['a', 'a', 'b', 'c', 'd', 'd']) == [['a', 'a'], ['b'], ['c'], ['d', 'd']]
