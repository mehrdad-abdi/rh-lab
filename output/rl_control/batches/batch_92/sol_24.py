def pack_consecutive_duplicates(lst):
    """
    Packs consecutive duplicates of elements in the given list into sublists.

    Args:
    lst (list): The input list containing elements.

    Returns:
    list: A list of sublists, where each sublist contains consecutive duplicates of the corresponding element in the input list.
    """
    if not lst:
        return []

    result = []
    current_sublist = [lst[0]]
    for i in range(1, len(lst)):
        if lst[i] == lst[i-1]:
            current_sublist.append(lst[i])
        else:
            result.append(current_sublist)
            current_sublist = [lst[i]]
    result.append(current_sublist)
    return result

# Check function with provided data points
assert pack_consecutive_duplicates([0, 0, 1, 2, 3, 4, 4, 5, 6, 6, 6, 7, 8, 9, 4, 4])==[[0, 0], [1], [2], [3], [4, 4], [5], [6, 6, 6], [7], [8], [9], [4, 4]]
assert pack_consecutive_duplicates([10, 10, 15, 19, 18, 18, 17, 26, 26, 17, 18, 10])==[[10, 10], [15], [19], [18, 18], [17], [26, 26], [17], [18], [10]]
assert pack_consecutive_duplicates(['a', 'a', 'b', 'c', 'd', 'd'])==[['a', 'a'], ['b'], ['c'], ['d', 'd']]
