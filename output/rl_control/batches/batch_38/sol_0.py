from itertools import groupby

def pack_consecutive_duplicates(lst):
    """
    Packs consecutive duplicates of elements in a list into sublists.
    
    :param lst: List of elements that may contain duplicates.
    :return: List of lists, where each sublist contains consecutive duplicates of the original list.
    """
    return [list(group) for _, group in groupby(lst)]

# Check function with provided data points
assert pack_consecutive_duplicates([0, 0, 1, 2, 3, 4, 4, 5, 6, 6, 6, 7, 8, 9, 4, 4])==[[0, 0], [1], [2], [3], [4, 4], [5], [6, 6, 6], [7], [8], [9], [4, 4]]
assert pack_consecutive_duplicates([10, 10, 15, 19, 18, 18, 17, 26, 26, 17, 18, 10])==[[10, 10], [15], [19], [18, 18], [17], [26, 26], [17], [18], [10]]
assert pack_consecutive_duplicates(['a', 'a', 'b', 'c', 'd', 'd'])==[['a', 'a'], ['b'], ['c'], ['d', 'd']]
